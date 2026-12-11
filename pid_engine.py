import os
import sys
import traceback
import json
from datetime import datetime


class PIDAttachmentEngine:

    def get_process_info(self, pid):
        """Get basic information about a process."""

        if not isinstance(pid, int) or pid <= 0:
            raise ValueError("PID must be a positive integer")

        if sys.platform == "win32":
            import ctypes
            from ctypes import wintypes

            PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
            handle = ctypes.windll.kernel32.OpenProcess(
                PROCESS_QUERY_LIMITED_INFORMATION,
                False,
                pid
            )

            if not handle:
                raise ProcessLookupError(
                    f"Cannot access process PID {pid}"
                )

            ctypes.windll.kernel32.CloseHandle(handle)

        else:
            os.kill(pid, 0)

        return {
            "pid": pid,
            "status": "Process exists",
            "checked_at": datetime.now().isoformat()
        }

    def capture_stack_trace(self):
        """Capture the current Python process stack traces."""

        frames = sys._current_frames()
        traces = {}

        for thread_id, frame in frames.items():
            traces[str(thread_id)] = "".join(
                traceback.format_stack(frame)
            )

        return traces

    def save_report(self, pid, traces):
        report = {
            "pid": pid,
            "captured_at": datetime.now().isoformat(),
            "stack_traces": traces
        }

        with open("stack_trace_report.json", "w") as file:
            json.dump(report, file, indent=4)

        print("Stack trace report saved successfully.")