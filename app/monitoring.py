import time
from threading import Lock

class PerformanceMonitor:
    def __init__(self):
        self._lock = Lock()
        self.requests = 0
        self.total_latency_ms = 0.0
        self.errors = 0

    def observe(self, latency_ms, error=False):
        with self._lock:
            self.requests += 1
            self.total_latency_ms += latency_ms
            if error:
                self.errors += 1

    def snapshot(self):
        with self._lock:
            avg = (
                self.total_latency_ms / self.requests
                if self.requests else 0.0
            )
            return {
                "requests": self.requests,
                "errors": self.errors,
                "average_latency_ms": round(avg, 3),
            }

    def reset(self):
        with self._lock:
            self.requests = 0
            self.total_latency_ms = 0.0
            self.errors = 0
