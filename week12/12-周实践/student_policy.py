"""第12周：学生实现输入校验与固定教学推理。"""

def validate(payload):
    """接收 JSON 对象；只接受 values 为 1–8 个整数（排除 bool），值在 -100..100。返回整数列表的新副本；其他输入抛 ValueError。"""
    if not isinstance(payload, dict) or set(payload) != {'values'}:
        raise ValueError
    values = payload['values']
    if not isinstance(values, list) or not 1 <= len(values) <= 8:
        raise ValueError
    if not all(type(x) is int and -100 <= x <= 100 for x in values):
        raise ValueError
    return values.copy()


def predict(values):
    """返回各数平方和，供固定教学推理使用。"""
    return sum(x * x for x in values)
