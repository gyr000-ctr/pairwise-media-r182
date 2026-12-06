import math
import time

import pytest

import q25_exiforient as pkg


def bad(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


GRID = [1, 2, 3, 4, 5, 6]


def twice(a, b):
    r1 = pkg.transform(GRID, 3, 2, a)
    r2 = pkg.transform(r1[0], r1[1], r1[2], b)
    r3 = pkg.transform(GRID, 3, 2, pkg.compose(a, b))
    return r2 == r3


CASES = [
    ("原样", lambda: pkg.transform(GRID, 3, 2, 1) == (GRID, 3, 2)),
    ("水平翻", lambda: pkg.transform(GRID, 3, 2, 2) == ([3, 2, 1, 6, 5, 4], 3, 2)),
    ("转 180", lambda: pkg.transform(GRID, 3, 2, 3) == ([6, 5, 4, 3, 2, 1], 3, 2)),
    ("垂直翻", lambda: pkg.transform(GRID, 3, 2, 4) == ([4, 5, 6, 1, 2, 3], 3, 2)),
    ("主对角翻", lambda: pkg.transform(GRID, 3, 2, 5) == ([1, 4, 2, 5, 3, 6], 2, 3)),
    ("顺时针 90", lambda: pkg.transform(GRID, 3, 2, 6) == ([4, 1, 5, 2, 6, 3], 2, 3)),
    ("副对角翻", lambda: pkg.transform(GRID, 3, 2, 7) == ([6, 3, 5, 2, 4, 1], 2, 3)),
    ("逆时针 90", lambda: pkg.transform(GRID, 3, 2, 8) == ([3, 6, 2, 5, 1, 4], 2, 3)),
    ("宽高互换", lambda: pkg.transform(GRID, 3, 2, 6)[1:] == (2, 3) and pkg.transform(GRID, 3, 2, 3)[1:] == (3, 2)),
    ("往返还原", lambda: all((lambda r, o: pkg.transform(r[0], r[1], r[2], pkg.undo(o))[0] == GRID)(pkg.transform(GRID, 3, 2, o), o) for o in range(1, 9))),
    ("非法方向", lambda: bad(lambda: pkg.transform(GRID, 3, 2, 0)) and bad(lambda: pkg.transform(GRID, 3, 2, 9))),
    ("像素数不符", lambda: bad(lambda: pkg.transform(GRID, 2, 2, 1))),
    ("单列图", lambda: pkg.transform([7, 8, 9], 1, 3, 6) == ([9, 8, 7], 3, 1)),
    ("单行图", lambda: pkg.transform([7, 8, 9], 3, 1, 8) == ([9, 8, 7], 1, 3)),
    ("复合与撤销", lambda: pkg.compose(6, 6) == 3 and pkg.compose(2, 2) == 1 and pkg.compose(6, 8) == 1 and all(twice(a, b) for a in range(1, 9) for b in range(1, 9)) and all(pkg.compose(pkg.compose(a, b), c) == pkg.compose(a, pkg.compose(b, c)) for a in range(1, 9) for b in range(1, 9) for c in range(1, 9)) and all(pkg.compose(a, pkg.undo(a)) == 1 for a in range(1, 9))),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
