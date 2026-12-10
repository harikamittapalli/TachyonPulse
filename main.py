import time
import threading
import asyncio
from collections import defaultdict

class TachyonPulse:
    def __init__(self):
        self.metrics = defaultdict(list)
        self.lock = threading.Lock()

    def profile(self, task_name, function, *args, **kwargs):
        start = time.perf_counter()

        try:
            result = function(*args, **kwargs)
            return result
        finally:
            elapsed = time.perf_counter() - start

            with self.lock:
                self.metrics[task_name].append(elapsed)

            print(f"{task_name}: {elapsed:.6f} seconds")

    def report(self):
        print("\n--- TachyonPulse Performance Report ---")

        for task, times in self.metrics.items():
            average = sum(times) / len(times)

            print(f"Task: {task}")
            print(f"Executions: {len(times)}")
            print(f"Average Time: {average:.6f} seconds")
            print("--------------------------------")


def sample_task():
    time.sleep(0.5)
    return "Task completed successfully"


if __name__ == "__main__":
    profiler = TachyonPulse()

    for i in range(3):
        profiler.profile(
            f"Task-{i+1}",
            sample_task
        )

    profiler.report()
