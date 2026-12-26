import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

from pos.cart import Cart, PaymentPlan
from pos.hub import LiveBackend, HubConnError, HubError
from pos.money import refund_total
from pos.store import Store
from pos.test_store import FakeHub, PRODUCTS as ROWS, METHODS
from shared.receipt import SaleReceipt, render_sale


class ReceiptIntegrityTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / 'kassa.db'
        self.store = Store(self.path)
        self.store.replace_products(ROWS)

    def tearDown(self):
        self.store.close()
        self.tmp.cleanup()

    def test_discounted_return_uses_original_net_amount(self):
        item = {'origin_item_id': 7, 'product_id': 1, 'ms_product_id': 'ms-1',
                'name': 'Non', 'price': 300000, 'sold_qty': '1',
                'refund_total': 270000, 'returned_qty': 0, 'returned_total': 0}
        backend = LiveBackend(FakeHub(), self.store, METHODS)
        self.assertEqual(backend.submit_return({'id': 1, 'net_total': 270000},
                         [{'item': item, 'qty': 1}], 'naqd'), 270000)
        payload = json.loads(self.store.pending()[0]['payload'])
        self.assertEqual(payload['items'][0]['origin_item_id'], 7)
        self.assertEqual(payload['payments'][0]['amount'], 270000)

    def test_partial_refunds_round_cumulatively(self):
        item = {'sold_qty': '3', 'refund_total': 799900}
        amounts = []
        for n in range(3):
            item['returned_qty'] = n
            item['returned_total'] = sum(amounts)
            amounts.append(refund_total(item, 1))
        self.assertEqual(amounts, [266633, 266634, 266633])

    def test_bonus_only_return_preserves_inventory_without_fake_payment(self):
        item = {'origin_item_id': 7, 'product_id': 1, 'name': 'Non', 'price': 300000,
                'sold_qty': '1', 'refund_total': 0}
        backend = LiveBackend(FakeHub(), self.store, METHODS)
        backend.submit_return({'id': 1, 'net_total': 0}, [{'item': item, 'qty': 1}], 'naqd')
        payload = json.loads(self.store.pending()[0]['payload'])
        self.assertEqual(payload['payments'], [])
        self.assertEqual(payload['items'][0]['quantity'], '1')

    def test_cash_retry_survives_restart_with_same_uuid(self):
        """Internet yo'q — amal navbatда qoladi va O'SHA uuid bilan ketadi.

        Kassir uchun to'siq yo'q: xato ko'rsatilmaydi, smena ham
        yopilaveradi. Bir xil uuid tufayli server ikki marta yozmaydi.
        """
        calls = []
        class CashHub:
            def cash(self, **payload):
                calls.append(payload)
                if len(calls) == 1:
                    raise HubConnError('response lost')
                return {'id': 42, 'duplicate': True}
        backend = LiveBackend(CashHub(), self.store, METHODS)
        self.assertTrue(backend.cash('out', 1000000)['offline'])
        self.assertEqual(self.store.pending_cash_for_tag(''), 1)
        # Dastur qayta ishga tushsa ham navbat diskda qoladi
        self.store.close()
        self.store = Store(self.path)
        backend = LiveBackend(CashHub(), self.store, METHODS)
        self.assertEqual(backend.flush_cash(), 1)
        self.assertEqual(calls[0]['local_uuid'], calls[1]['local_uuid'])
        self.assertEqual(self.store.pending_cash_for_tag(''), 0)

    def test_old_stuck_cash_operation_is_adopted(self):
        """1.17.17 gacha tiqilib qolgan amal yangilangach o'zi ketadi."""
        self.store.set('pending_cash_operation', json.dumps(
            {'kind': 'out', 'amount': 500000, 'comment': '',
             'local_uuid': 'eski-uuid', 'shift_id': None}))
        sent = []
        class CashHub:
            def cash(self, **payload):
                sent.append(payload)
                return {'id': 7}
        backend = LiveBackend(CashHub(), self.store, METHODS)
        self.assertEqual(backend.flush_cash(), 1)
        self.assertEqual(sent[0]['local_uuid'], 'eski-uuid')
        self.assertFalse(self.store.get('pending_cash_operation'))

    def test_rejected_cash_operation_does_not_block_the_queue(self):
        class CashHub:
            def cash(self, **payload):
                raise HubError('Ochiq smena yo\'q')
        backend = LiveBackend(CashHub(), self.store, METHODS)
        with self.assertRaises(HubError):
            backend.cash('in', 1000)
        # Navbatda qolmaydi — aks holda har flushда takrorlanardi
        self.assertEqual(self.store.pending_cash_for_tag(''), 0)

    def test_offline_receipt_becomes_official_after_delivery(self):
        hub = FakeHub(online=False)
        backend = LiveBackend(hub, self.store, METHODS)
        cart = Cart()
        cart.add(self.store.by_barcode(ROWS[0]['barcode']), 1)
        plan = PaymentPlan(cart.total)
        plan.add_cash(cart.total)
        backend.submit(cart, plan)
        payload = json.loads(self.store.pending()[0]['payload'])
        number = backend.last_receipt_number
        self.assertEqual(number, 'Yuborilmagan ' + payload['local_uuid'][:8].upper())
        receipt = SaleReceipt(market='Sevimli', point='Test', cashier='Test', shift_no=1,
            number=number, when=datetime.now(), items=[], gross_total=cart.total,
            discount_total=0, net_total=cart.total)
        for width in (32, 48):
            text = render_sale(receipt, width)
            self.assertIn(number, text)
            self.assertTrue(all(len(line) <= width for line in text.splitlines()))
        hub.online = True
        self.assertEqual(backend.flush(), 1)
        saved = json.loads(self.store.recent_sales(1)[0]['payload'])
        self.assertEqual(saved['receipt_number'], 'ОТ-0001')

    def test_pending_local_refund_is_included_in_next_quote(self):
        item = {'origin_item_id': 7, 'product_id': 1, 'ms_product_id': 'ms-1',
                'name': 'Non', 'price': 300000, 'sold_qty': '3',
                'refund_total': 799900, 'returned_qty': 0, 'returned_total': 0}
        class ReturnHub(FakeHub):
            def returnable_sales(self, query='', offset=0):
                return [{'id': 1, 'net_total': 799900, 'items': [dict(item)]}]
        backend = LiveBackend(ReturnHub(), self.store, METHODS)
        backend.submit_return({'id': 1, 'net_total': 799900}, [{'item': item, 'qty': 1}], 'naqd')
        quoted = backend.returnable_sales()[0]['items'][0]
        self.assertEqual(quoted['returned_qty'], '1')
        self.assertEqual(refund_total(quoted, 1), 266634)


class SalomBannerTest(unittest.TestCase):
    """Chek pastidagi salom bar: to'g'ri ESC/POS rasm, oq fon, qora yozuv."""

    def _raster(self, data):
        self.assertEqual(data[:4], b"\x1dv0\x00")
        width_bytes = data[4] + data[5] * 256
        height = data[6] + data[7] * 256
        self.assertEqual(len(data), 8 + width_bytes * height)
        return width_bytes, height, data[8:]

    def test_banner_fits_paper_and_is_mostly_white(self):
        from pos.receipt_thanks import THANKS_58, THANKS_80
        for data, paper_bytes in ((THANKS_80, 72), (THANKS_58, 48)):
            width_bytes, height, body = self._raster(data)
            self.assertEqual(width_bytes, paper_bytes)
            self.assertGreater(height, 60)
            black = sum(bin(b).count("1") for b in body)
            # Qora fon emas: qora nuqta 35% dan kam bo'lsin
            self.assertLess(black / (len(body) * 8), 0.35)

    def test_fallback_text_has_greeting_and_no_reverse_mode(self):
        from datetime import date
        from unittest import mock
        from pos import printer
        self.assertIn("UYDAGILARGA BIZDAN SALOM!", printer.THANK_YOU)
        self.assertIn("Instagram: @sevimlimarket.uz", printer.THANK_YOU)
        with mock.patch.object(printer, "new_year_active", return_value=False):
            bar = printer._thank_you_bar(48)
        self.assertNotIn(printer.REVERSE_ON, bar)
        self.assertIn(b"UYDAGILARGA BIZDAN SALOM!", bar)
        self.assertEqual(printer.thank_you_lines(date(2027, 2, 1)),
                         printer.THANK_YOU)

    def test_new_year_banner_fits_paper_and_is_mostly_white(self):
        from pos.receipt_newyear import NEWYEAR_58, NEWYEAR_80
        for data, paper_bytes in ((NEWYEAR_80, 72), (NEWYEAR_58, 48)):
            width_bytes, height, body = self._raster(data)
            self.assertEqual(width_bytes, paper_bytes)
            self.assertGreater(height, 60)
            black = sum(bin(b).count("1") for b in body)
            self.assertLess(black / (len(body) * 8), 0.35)

    def test_new_year_greeting_only_in_its_dates(self):
        from datetime import date
        from unittest import mock
        from pos import printer
        from pos.receipt_newyear import NEWYEAR_80
        from pos.receipt_thanks import THANKS_80
        for day in (date(2026, 12, 26), date(2027, 1, 1), date(2027, 1, 31)):
            self.assertTrue(printer.new_year_active(day))
            lines = printer.thank_you_lines(day)
            self.assertIn("SEVIMLI YILINGIZ BO'LSIN!", lines)
            self.assertIn("2027-YIL", lines)
            self.assertIn("Instagram: @sevimlimarket.uz", lines)
        for day in (date(2026, 11, 30), date(2027, 2, 1), date(2027, 12, 26)):
            self.assertFalse(printer.new_year_active(day))
        with mock.patch.object(printer, "new_year_active", return_value=True):
            self.assertEqual(printer._thanks_bytes("80"), NEWYEAR_80)
            bar = printer._thank_you_bar(48)
            self.assertIn(b"SEVIMLI YILINGIZ BO'LSIN!", bar)
            self.assertNotIn(printer.REVERSE_ON, bar)
        with mock.patch.object(printer, "new_year_active", return_value=False):
            self.assertEqual(printer._thanks_bytes("80"), THANKS_80)
