import math
import time

import pytest

import q25_halffmt as pkg


def bad(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


CASES = [
    ("一", lambda: pkg.encode(1.0) == 0x3C00 and pkg.encode(pkg.decode(0x3C00)) == 0x3C00),
    ("负零保号", lambda: pkg.encode(-0.0) == 0x8000 and math.copysign(1.0, pkg.decode(0x8000)) < 0),
    ("最大正规数", lambda: pkg.encode(65504.0) == 0x7BFF),
    ("上溢到无穷", lambda: pkg.encode(65520.0) == 0x7C00 and pkg.encode(float("inf")) == 0x7C00),
    ("NaN 编码", lambda: pkg.encode(float("nan")) == 0x7E00),
    ("次正规数", lambda: pkg.decode(0x0001) == 2.0 ** -24 and pkg.encode(2.0 ** -24) == 0x0001),
    ("下溢到零", lambda: pkg.encode(1e-8) == 0x0000 and pkg.encode(2.0 ** -25) == 0x0000),
    ("解码极值", lambda: pkg.decode(0x7BFF) == 65504.0 and pkg.decode(0xFC00) == float("-inf")),
    ("就近取偶平局", lambda: pkg.encode(1.0 + 2.0 ** -11) == 0x3C00 and pkg.encode(1.0 + 3.0 * 2.0 ** -11) == 0x3C02),
    ("向零截断", lambda: pkg.encode(1.0 + 3.0 * 2.0 ** -11, "rtz") == 0x3C01),
    ("非法入参", lambda: bad(lambda: pkg.encode(1.0, "down")) and bad(lambda: pkg.decode(65536)) and bad(lambda: pkg.decode(-1))),
    ("可精确表示", lambda: pkg.exact(1.5) and pkg.exact(65504.0) and not pkg.exact(0.1) and not pkg.exact(65520.0) and all(pkg.encode(pkg.decode(pkg.encode(x))) == pkg.encode(x) for x in (0.1, 1.0, -0.0, 65504.0, 1e-8, 2.0 ** -25))),
    ("加法与次正规", lambda: pkg.add_bits(0x3C00, 0x3C00) == 0x4000 and pkg.add_bits(0x0001, 0x0001) == 0x0002),
    ("算术只舍入一次", lambda: pkg.add_bits(0x3C00, 0x1000) == 0x3C00 and pkg.mul_bits(0x3C00, 0x3C00) == 0x3C00),
    ("特殊值传播", lambda: pkg.add_bits(0x7C00, 0xFC00) == 0x7E00 and pkg.mul_bits(0x0000, 0x7C00) == 0x7E00 and pkg.mul_bits(0x7BFF, 0x7BFF) == 0x7C00 and pkg.add_bits(0x7E01, 0x3C00) == 0x7E00),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
