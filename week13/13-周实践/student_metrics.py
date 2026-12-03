"""学生填写：吞吐量、近似 P95 与结果计数。"""

import math
from numbers import Real


def summarize(latencies_ms, elapsed_s, failures):
    """latencies_ms 是成功请求的非空非负数列表；elapsed_s > 0；failures 非负整数。
    返回 {success, failures, throughput_rps, p95_ms}。吞吐量 = 成功数/总耗时；P95 用 nearest-rank。非法输入抛 ValueError。"""
    def finite_number(value):
        if isinstance(value, bool) or not isinstance(value, Real):
            return False
        try:
            return math.isfinite(value)
        except (OverflowError, TypeError, ValueError):
            return False

    if not isinstance(latencies_ms, list) or not latencies_ms:
        raise ValueError('latencies_ms must be a nonempty list')
    if any(not finite_number(value) or value < 0 for value in latencies_ms):
        raise ValueError('latencies must be finite nonnegative numbers')
    if not finite_number(elapsed_s) or elapsed_s <= 0:
        raise ValueError('elapsed_s must be a finite positive number')
    if isinstance(failures, bool) or not isinstance(failures, int) or failures < 0:
        raise ValueError('failures must be a nonnegative integer')

    values = sorted(latencies_ms)
    success = len(values)
    rank = math.ceil(0.95 * success)
    return {
        'success': success,
        'failures': failures,
        'throughput_rps': success / elapsed_s,
        'p95_ms': values[rank - 1],
    }
