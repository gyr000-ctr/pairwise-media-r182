import math
import time

import pytest

import q25_guardpoly as pkg


def bad(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


SQUARE = [(0.0, 0.0), (2.0, 0.0), (2.0, 2.0), (0.0, 2.0)]
L_SHAPE = [(0.0, 0.0), (2.0, 0.0), (2.0, 1.0), (1.0, 1.0), (1.0, 2.0), (0.0, 2.0)]
BIG = [(0.0, 0.0), (4.0, 0.0), (4.0, 4.0), (0.0, 4.0)]
HOLE = [(1.5, 1.5), (2.5, 1.5), (2.5, 2.5), (1.5, 2.5)]


def holed():
    return pkg.Boundary(BIG, [HOLE])


CASES = [
    ("内部点", lambda: pkg.Boundary(SQUARE).contains((1.0, 1.0))),
    ("外部点", lambda: pkg.Boundary(SQUARE).contains((3.0, 1.0)) is False),
    ("边上点", lambda: pkg.Boundary(SQUARE).contains((2.0, 1.0))),
    ("顶点", lambda: pkg.Boundary(SQUARE).contains((0.0, 2.0))),
    ("面积", lambda: pkg.Boundary(SQUARE).area() == 4.0),
    ("绕向不影响面积", lambda: pkg.Boundary([(0.0, 0.0), (0.0, 2.0), (2.0, 2.0), (2.0, 0.0)]).area() == 4.0),
    ("外侧最近点", lambda: pkg.Boundary(SQUARE).nearest((3.0, 1.0)) == ((2.0, 1.0), 1.0)),
    ("内侧最近点", lambda: pkg.Boundary(SQUARE).nearest((1.0, 0.5)) == ((1.0, 0.0), 0.5)),
    ("顶点最近", lambda: pkg.Boundary(SQUARE).nearest((3.0, 3.0))[0] == (2.0, 2.0)),
    ("凸多边形", lambda: pkg.Boundary(SQUARE).is_convex() and pkg.Boundary(BIG, [HOLE]).is_convex()),
    ("凹多边形", lambda: pkg.Boundary(L_SHAPE).is_convex() is False),
    ("退化多边形", lambda: bad(lambda: pkg.Boundary([(0.0, 0.0), (1.0, 1.0), (2.0, 2.0)]))),
    ("点数不足与重合", lambda: bad(lambda: pkg.Boundary([(0.0, 0.0), (1.0, 1.0)])) and bad(lambda: pkg.Boundary([(0.0, 0.0), (1.0, 0.0), (1.0, 0.0), (0.0, 1.0)]))),
    ("闭合写法与非有限", lambda: pkg.Boundary([(0.0, 0.0), (2.0, 0.0), (2.0, 2.0), (0.0, 2.0), (0.0, 0.0)]).area() == 4.0 and bad(lambda: pkg.Boundary([(0.0, 0.0), (float("inf"), 0.0), (1.0, 1.0)]))),
    ("挖洞", lambda: holed().area() == 15.0 and holed().contains((2.0, 2.0)) is False and holed().contains((2.0, 1.5)) is False and holed().contains((0.5, 0.5)) and abs(holed().nearest((2.0, 2.0))[1] - 0.5) <= 1e-9 and bad(lambda: pkg.Boundary(BIG, [[(3.5, 3.5), (5.5, 3.5), (5.5, 5.5)]]))),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
