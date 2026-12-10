import time
import threading
import asyncio
from profiler import profile_function


async def sample_task():
    await asyncio.sleep(1)
    print("Async task completed")


def main():
    print("TachyonPulse - Performance Profiler")

    start = time.perf_counter()

    threads = []

    for i in range(3):
        t = threading.Thread(
            target=lambda: time.sleep(1)
        )
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    end = time.perf_counter()

    print(f"Execution Time: {end - start:.4f} seconds")

    asyncio.run(sample_task())


if __name__ == "__main__":
    main()

