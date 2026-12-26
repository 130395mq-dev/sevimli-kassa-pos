"""
Chek pastidagi yangi yil tabrigi rasmini yasaydi → pos/receipt_newyear.py.

    python tools/chek_tabrik_yasash.py [yil]

Rasm: «2027-YIL — SEVIMLI YILINGIZ BO'LSIN!» + Instagram, oq fonda qora yozuv
(ESC/POS raster, GS v 0). Kerak: Pillow va DejaVu Sans Bold shrifti.
Keyingi yil uchun: shu skriptni yangi yil bilan ishga tushirib,
pos/printer.py dagi NEW_YEAR_FROM / NEW_YEAR_UNTIL sanalarini surish kifoya.
"""

import base64
import math
import sys
import textwrap
import zlib
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
INSTAGRAM = "Instagram: @sevimlimarket.uz"
GREETING = "SEVIMLI YILINGIZ BO'LSIN!"


def _snowflake(d, cx, cy, r, w):
    for k in range(6):
        a = math.radians(60 * k + 30)
        ex, ey = cx + r * math.cos(a), cy + r * math.sin(a)
        d.line((cx, cy, ex, ey), fill=0, width=w)
        mx, my = cx + 0.6 * r * math.cos(a), cy + 0.6 * r * math.sin(a)
        for s in (-1, 1):
            b = a + s * math.radians(45)
            d.line((mx, my, mx + 0.32 * r * math.cos(b),
                    my + 0.32 * r * math.sin(b)), fill=0, width=w)


def _text(d, cx, top, text, size):
    """Matnni gorizontal markazga, yuqori chetini `top` ga qo'yadi."""
    f = ImageFont.truetype(FONT, size)
    l, t, r, b = d.textbbox((0, 0), text, font=f)
    d.text((cx - (r - l) / 2 - l, top - t), text, font=f, fill=0)
    return (r - l), (b - t)


def banner(width: int, height: int, year: str) -> Image.Image:
    k = width / 576
    S = 4  # kattaroq chizib kichraytiramiz — harf chetlari tekis chiqadi
    W, H = width * S, height * S
    im = Image.new("L", (W, H), 255)
    d = ImageDraw.Draw(im)
    u = k * S
    d.rounded_rectangle((3 * u, 3 * u, W - 3 * u, H - 3 * u),
                        radius=18 * u, outline=0, width=round(3 * u))
    cx = W / 2
    yw, yh = _text(d, cx, 15 * u, f"{year}-YIL", round(56 * u))
    ycy = 15 * u + yh / 2
    for s in (-1, 1):
        _snowflake(d, cx + s * (yw / 2 + 50 * u), ycy, 22 * u, round(4 * u))
        _snowflake(d, cx + s * (yw / 2 + 104 * u), ycy - 6 * u, 12 * u,
                   round(3 * u))
    _text(d, cx, 75 * u, GREETING, round(33 * u))
    d.line((60 * u, 128 * u, W - 60 * u, 128 * u), fill=0, width=round(2 * u))
    _text(d, cx, 142 * u, INSTAGRAM, round(27 * u))
    im = im.resize((width, height), Image.LANCZOS)
    return im.point(lambda p: 0 if p < 140 else 255).convert("1")


def raster(im: Image.Image) -> bytes:
    """ESC/POS GS v 0: 1 bit = qora nuqta."""
    w, h = im.size
    body = bytes(b ^ 0xFF for b in im.tobytes())
    wb = w // 8
    return b"\x1dv0\x00" + bytes([wb % 256, wb // 256, h % 256, h // 256]) + body


def _pack(data: bytes) -> str:
    s = base64.b64encode(zlib.compress(data, 9)).decode()
    return "\n".join(f'    "{ln}"' for ln in textwrap.wrap(s, 76))


def main():
    year = sys.argv[1] if len(sys.argv) > 1 else "2027"
    root = Path(__file__).resolve().parent.parent
    b80, b58 = banner(576, 196, year), banner(384, 129, year)
    out = f'''"""
Chek pastidagi yangi yil tabrigi: «{year}-YIL — {GREETING}» + Instagram.
ESC/POS raster (GS v 0) — oq fon, qora yozuv. tools/chek_tabrik_yasash.py
bilan yasalgan; qo'lda tahrirlanmaydi.
"""

import base64
import zlib


def _unpack(data: str) -> bytes:
    return zlib.decompress(base64.b64decode(data))


#: 80 mm qog'oz: 576x196 nuqta
NEWYEAR_80 = _unpack(
{_pack(raster(b80))}
)

#: 58 mm qog'oz: 384x129 nuqta
NEWYEAR_58 = _unpack(
{_pack(raster(b58))}
)
'''
    (root / "pos" / "receipt_newyear.py").write_text(out, encoding="utf-8")
    if len(sys.argv) > 2:  # ko'rib chiqish uchun PNG
        b80.save(sys.argv[2] + "-80.png")
        b58.save(sys.argv[2] + "-58.png")


if __name__ == "__main__":
    main()
