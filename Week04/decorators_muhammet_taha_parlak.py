import time
import tracemalloc
from functools import wraps


def performance(fn):

    @wraps(fn)
    def wrapper(*args, **kwargs):
        tracemalloc.start()
        start = time.perf_counter()
        try:
            return fn(*args, **kwargs)
        finally:
            performance.total_time += time.perf_counter() - start
            _, peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()
            performance.counter += 1
            performance.total_mem += peak

    return wrapper


performance.counter = 0
performance.total_time = 0
performance.total_mem = 0
