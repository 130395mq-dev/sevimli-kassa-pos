"""
Chek pastidagi yangi yil tabrigi: «YANGI YILINGIZ BILAN!» + 2027 + Instagram.
ESC/POS raster (GS v 0) — oq fon, qora yozuv. tools/chek_tabrik_yasash.py
bilan yasalgan; qo'lda tahrirlanmaydi.
"""

import base64
import zlib


def _unpack(data: str) -> bytes:
    return zlib.decompress(base64.b64decode(data))


#: 80 mm qog'oz: 576x196 nuqta
NEWYEAR_80 = _unpack(
    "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"
)

#: 58 mm qog'oz: 384x129 nuqta
NEWYEAR_58 = _unpack(
    "eNrt2M9q40YYAPAZJnj2EDxLe/HB61nYF3BvKQhNb32NXfbQq0OhVUFECobmUuwXKM1r7GEpMiqr"
    "yxK/QOmO0UG3RsaH1dJB0/kjWbLjZKPCshQiYjuxflI+ffPNjDRPfhiDMTgHn3yjssMmAJCdNgB5"
    "l2BwiMIuHvJet6udHHfz42E3Pxh8Wn88bv1xtrNL3OpdtBIod5Fc5DAnlyQkF9zHcrpS7ckEjjlg"
    "4Ayf89ozrL2D5SoHBaXGe0TGxpfGh21P8UKgwiHa+67xuUcrL7UPwqDlyXxaIuHQ8MXWFx4DMYcF"
    "cKnx0Y6/tB7AHLh+5V2AuP679heNx+/QO1Q6rva0MF54vvKIV/6fHY9KfNjj2m94kOz4Obq2nuTG"
    "/2U8iar8rPlPLQ8Fnk+VJyo/hNeexpyENv9Q+azxoFAZyl4bj61fGk+BzSdc5f6ux7VHUcu7wMYP"
    "ee69b3vVOKlwYeOTwkcx95UnFzFHsvCCcN/THe8qL3Y8aPt0Jeh54+OCKV9UHivP2vG4SHmSVl7O"
    "laeJqR+XXsQyi/w9D1MuTH1WflGo+kyrepNZ6Hu07X244Weo5SN1tPWqveR16Pg3vA8kbHwBS2R8"
    "YbzrkZb/j/33wX9Wf+tUMD7s+3bKkSFAeh6MgJkP9aRyl6eSqxcgsoAf8bYHMVmoV0ilqD0sb/jI"
    "+Mh6AQIZUVnWHhmPW95Owqw6f6kC52ra357fvJNW/1V1ryM3Z2BzdWKa03jrQbHvTzL91sdP1YeD"
    "SliSfAR0nozkkyfqPRk23ktCAP/sYx3WGEokcDHQHmvf4xMVKczcxjvaiz42YQHjTbqMJ9anTuPZ"
    "OxWc6JOo8gWynugToHzCdDOKxqMPejbt08aLHa8nWvrHXn7kjNl7mxJvvf4Ci1O5l59nOs73Vx+4"
    "bU7rFaLGX/54rT4uo1b8KhcqQnu5+mprbwyxe1vxO9+G23qova4aFm3rAW5a+XEy7ZktKVIYr/+F"
    "rRBTDzAdNX6QNvUGaG581QTbesuG+/UjbXoYN56q7wJ7kycP1tvmb5ufIDJeJ9dAlZ+luTVs1T83"
    "+Q+Ml6HxOjrrS5N/tN+/qvaFEpj2VUm0HQsVk7ND/dG39aNTo+pHHVb7fOIe8HV9qryYFii3HcvU"
    "50HPTTqN1+lExuPDvu5fKi+6fxHtTfc64pPhwfGk6r+6o6v+K3WeQNN/b/p6fJDV+BBW/Q2KW8ar"
    "qPZm/JEhqQq2vHt8k3Z8U94WCCzvGj+1p/pHHVM9S0zu9qVOJNE+uoc/9JDwMD8++M/p7/ls/ZDP"
    "/6mPbhl1PDPAtZdA7PMjr6c/u5U3/PaQxrcWSWS91wO3+AHG4fMjcDQA36idMFK/A/DosQcePT0G"
    "X4a9PZ8JutwIuhaSbFZRD8SCzUanpe+lr4vgYjNj8xyPzPRQ+ZItNyVTfi5X0fHZSxEsh6dSeOqJ"
    "Kkg2vwbLPX91gsO+t+Zo7qyj4/I7sE6Gp9lvXrp0YDJ9NUlDPDIxVX7GMCwn6yiYneTg0Ztnucyc"
    "02TkpfMhS1AeaI9b8c9oMtVeWv9SyPRV5QPlpfb9tscZnk3Wi9T650LGtV8nqAhi5YdtD7ILFf8i"
    "np2o+K+jYY7yyq8S9HqCpsnopO2/yrLf2XpxbXwwHXqL2r9PkLruTVK28zNj8aakJv511PsCCbb1"
    "Kv452/Ug7tFwdXW0Dr//ZfAiwup+iwL+Yno8jn8efP0GYRKuzt+ycL+eq+kWJferf8Z36vPjvu4G"
    "j+/new/jyU1/0tF3XZ/suv7ZdX216/ot7uY5irpwFHVd39b3p53Wzz/x9i+asoHz"
)
