"""EXIF 方向重排（初始未实现，仅标准库）。"""


def transform(pixels, width, height, orientation):
    """按方向重排"""
    raise NotImplementedError


def undo(orientation):
    """逆方向"""
    raise NotImplementedError


def compose(a, b):
    """先 a 后 b 的等值朝向"""
    raise NotImplementedError
