import time
import threading
import asyncio
from profiler import TachyonProfiler


async def sample_task():
    await asyncio.sleep(1)
    print("Async task completed")


def main():
    print("TachyonPulse - Performance Profiler")

    profiler = TachyonProfiler()

    # Measure multithreading execution
    start_time = profiler.start()

    threads = []

    for i in range(3):
        t = threading.Thread(target=lambda: time.sleep(1))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    profiler.stop("Multithreading", start_time)

    # Measure asynchronous execution
    start_time = profiler.start()
    asyncio.run(sample_task())
    profiler.stop("Async task", start_time)

    # Display performance report
    profiler.report()


if __name__ == "__main__":
    main()
    def greet_user(name):
    message = "Welcome to TachyonPulse dashboard, " + name
    print(message)
    return message

greet_user("Harika")
def format_duration(seconds):
    minutes = int(seconds // 60)
    remaining_seconds = seconds % 60
    return f"{minutes}m {remaining_seconds:.2f}s"
