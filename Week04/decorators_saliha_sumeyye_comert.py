import time
import tracemalloc
from functools import wraps


def performance(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        tracemalloc.start()
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            performance.total_time += time.perf_counter() - start
            performance.total_mem += tracemalloc.get_traced_memory()[1]
            tracemalloc.stop()
            performance.counter += 1

    return wrapper


performance.counter = 0
performance.total_time = 0
performance.total_mem = 0
