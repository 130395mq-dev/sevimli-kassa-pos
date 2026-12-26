"""
Chek pastidagi yangi yil tabrigi: «2027-YIL — SEVIMLI YILINGIZ BO'LSIN!» + Instagram.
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
    "eNrt2M9u2zYYAPBPYBH2YJjFdsnBIwfsAZbdPMwI9ygteuixDgpsGmZEDALUl8F+gaF7jR6CjYGB"
    "+jIkr8DAwHysDA+LCgjkPlJ/IjktGh162BDlnyz9zHz89JGW+MUPB3AAJ/DJN+E6bDmA67RBZLoE"
    "QxVRXXxk9rr1dtzr5g8G3fz+frnT/0gc7/XEAUgF0mCWDRwDu8qoafneQbnztf8lnQaXEpdHzqWQ"
    "gLjKaRpO/930vgmpgjeRy4izhVe1j/DCwl7pwyWTOnjfOHEueKnleemJ96zy/pAo2s+os+hPvBda"
    "nlTtZ96rwg/W+MMoHhnRjKWWaO8NCJNU3qRDgPWw8KO1gkmfYkAHJGMmIRg5MAMsdVHhiRkfQvTX"
    "qPCHzxXYPjMhTqGT0Hmhgaa29DQdJxD9ExdeYNaP+0zf8u8qT9LxMVZ+VvYX/8q+CD7DTqrgFfjr"
    "UPpsnBcpqfKTXCRtj994KSpvX9ib/Ph4jt6+a/hk1/92PbuJhz/HQy7UCU0LD/4bS6P0QLFJuC77"
    "O3qmynrALErvbeETEzXqIVqX+Rw8q+oHL5H3/qxF3fb19Qr1kIR4pPbxkMx7l0pdx2Mb9QB46IlL"
    "fX+xJNGz1DfY8IS5l35yKP3jOp/WF5kSZteHfNLGeEn6vqCxbL3HXQyp6fOxbY+vw1APNANfD5h+"
    "9EnDp+NJ2xf1xtLgnReh9816a/mi3jBwrOfIx9ryRb01/aBPi/HFjB9f6sY7f2nNeLgzP4hifsiL"
    "8aiZaXnIdueTcn7A8368qx0frm/bF/MD4sz7MBpuPMk/1H7kpxSnd/zt9vtl/JDo0L4Kc0wd//i9"
    "/uPzbe3vuN37/7+PLLMjckn1ZAQxMaM0JecmphnHiVjgFEqmyr8gJ7rw1DGHnnmfRWaCfpHGwnKJ"
    "HgcEepZzQU9M7e2IzpnJvU+zwsvCW+ZOp0qgn1bts1OmeOUBOfosPu5zOATO2XQxVbzX9PjF2Zxt"
    "gv+p9BMovCDoB8DFsu1Z6RPjfR5n6PE9nJMVth98GT8zzCJnL4KX2nsbPE6PlkeG4vDnfF3nB/PJ"
    "BGPfnXkvgr+I02OOHwzY0eAzzq8rTzA/7BVjsvDK+8s4TTgxVfuYT/5j5SFhlqL/Y+Q9A+/XcXbM"
    "ifbxex9Zzn+uPZsDPWNMNPwywwjwloKz4OGQc1l7ij5ve0wopl6hF8R7/D9hRvO+h+0T9P2Wn2Dq"
    "8bNZCKqpeoRe1PnH+sEbGQYjmQfvtovzrKwHPKepw26jNzc+uuXLerMUPwwcppWzRv6DVw1vMkxh"
    "UZ8WC9Lnn1Xt15Nje9PVLXDzxf18cu/v/af2d3y2vs/nf9TrD9yixuGhqbkEErx/IKeNg/aWr99y"
    "4xuLJK46G8MH/D6l6vEDeLAP3+PJSOM+wMNHMTz8sgefq70dv87F5TYXm9yx7ZXeg0UuZ/zITuLV"
    "WZZMtzM5TykPD2ilt/JyayX6ubvSveOneXI5OHJ5vHJ5stz+mlzu+IshVf14Y8h8tNE9+ww2y8HR"
    "+lW8uhxFy9PX45WinKgbP5M0suONTmbDFB6++Sp169HRkser+UAuSZp4Txvxz8Ty1HtX+Ke5W70u"
    "fYLeed9verqms/HmfFX4x7lbVH6zJFmyQD9oelhPMf7zxWyI8b/Vg5Skpb9akrMxOV3yYdN/s17/"
    "Ljfnb4NPTgfxeeWvlwT7vV3aZn5mcrG1IsS/0XufkVzWHuOfy7aHxZ5QVxcPNurFL/tPNMUndAHm"
    "yWnvYPFy/9s3hDJ1dfJnfT9Tb+XSHVnerf6ladXnx301DB7dze/dzye3/bCj3++4ntl1/bPr+mrX"
    "9VvazRuiu3DUHde3QXZcP//E2782+3h1"
)
