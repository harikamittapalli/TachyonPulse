import asyncio
import time
import os
from datetime import datetime
from fastapi import FastAPI
from pid_engine import PIDAttachmentEngine

app = FastAPI(title="TachyonPulse Workload Simulator")

memory_store = []
pid_engine = PIDAttachmentEngine()


@app.get("/")
async def home():
    return {"message": "TachyonPulse Workload Simulator is running"}


@app.get("/cpu")
async def cpu_spike():
    start = time.perf_counter()

    total = sum(i * i for i in range(1_000_000))

    elapsed = time.perf_counter() - start

    return {
        "task": "CPU spike",
        "result": total,
        "execution_time": round(elapsed, 4)
    }


@app.get("/block")
async def event_loop_blocker():
    start = time.perf_counter()

    time.sleep(0.5)

    return {
        "task": "Event loop blocker",
        "blocked_for": round(time.perf_counter() - start, 4)
    }


@app.get("/memory")
async def memory_growth():
    memory_store.append("TachyonPulse test data " * 1000)

    return {
        "task": "Memory growth",
        "stored_items": len(memory_store)
    }


@app.get("/async")
async def async_task():
    await asyncio.sleep(1)

    return {"task": "Async task completed"}


@app.get("/pid/{process_id}")
async def capture_process(process_id: int):
    traces = pid_engine.capture_stack_trace()
    return {
        "pid": process_id,
        "stack_traces": traces
    }


@app.get("/pid/{process_id}/save")
async def save_process_report(process_id: int):
    traces = pid_engine.capture_stack_trace()
    pid_engine.save_report(process_id, traces)

    return {"message": "Stack trace report saved successfully"}