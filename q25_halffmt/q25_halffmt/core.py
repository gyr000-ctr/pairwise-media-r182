"""binary16 半精度编解码（初始未实现，仅标准库）。"""


def encode(x, mode="rne"):
    """浮点转 16 位"""
    raise NotImplementedError


def decode(bits):
    """16 位转浮点"""
    raise NotImplementedError


def exact(x):
    """是否可精确表示"""
    raise NotImplementedError


def add_bits(a, b):
    """半精度加法"""
    raise NotImplementedError


def mul_bits(a, b):
    """半精度乘法"""
    raise NotImplementedError
