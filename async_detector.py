import asyncio
import time
from collections import defaultdict


class AsyncBlockerDetector:
    def __init__(self, threshold=0.1):
        self.threshold = threshold
        self.blocking_events = []

    async def monitor(self, task_name, coroutine):
        start_time = time.perf_counter()

        await coroutine

        elapsed = time.perf_counter() - start_time

        if elapsed > self.threshold:
            self.blocking_events.append({
                "task": task_name,
                "elapsed_time": round(elapsed, 4)
            })

    def report(self):
        return self.blocking_events


async def normal_task():
    await asyncio.sleep(0.2)


async def blocking_task():
    time.sleep(0.5)


async def main():
    detector = AsyncBlockerDetector(threshold=0.1)

    await detector.monitor("normal_task", normal_task())
    await detector.monitor("blocking_task", blocking_task())

    print("Async Task Report:")
    for event in detector.report():
        print(event)


if __name__ == "__main__":
    asyncio.run(main())