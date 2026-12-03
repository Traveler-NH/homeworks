"""第 13 周演示 3：线程池 vs 进程池耗时对比（IO 密集 vs CPU 密集）
在 VS Code / PyCharm 中直接点击运行，10 秒内直观感受两种池子的适用场景。
"""

import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor


def io_task(x: int) -> int:
    time.sleep(0.5)
    return x


def cpu_task(n: int) -> int:
    return sum(i * i for i in range(n))


def benchmark(label: str, fn) -> None:
    t0 = time.perf_counter()
    fn()
    print(f"{label:<28s}: {time.perf_counter() - t0:.2f} s")


def main() -> None:
    print("=== 1. IO 密集型任务（4 × sleep 0.5s）===")
    benchmark("串行执行", lambda: [io_task(i) for i in range(4)])
    benchmark(
        "ThreadPoolExecutor(4)",
        lambda: list(ThreadPoolExecutor(max_workers=4).map(io_task, range(4))),
    )

    print("\n=== 2. CPU 密集型任务（4 × 平方和计算）===")
    nums = [1_500_000] * 4
    benchmark("串行执行", lambda: [cpu_task(n) for n in nums])
    benchmark(
        "ThreadPoolExecutor(4)",
        lambda: list(ThreadPoolExecutor(max_workers=4).map(cpu_task, nums)),
    )
    benchmark(
        "ProcessPoolExecutor(4)",
        lambda: list(ProcessPoolExecutor(max_workers=4).map(cpu_task, nums)),
    )


if __name__ == "__main__":
    main()
