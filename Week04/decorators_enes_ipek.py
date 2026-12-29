import time
import tracemalloc


def performance(func):
    def wrapper(*args, **kwargs):
        tracemalloc.start()
        start = time.perf_counter()

        try:
            result = func(*args, **kwargs)
        finally:
            end = time.perf_counter()
            current, peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()

            performance.counter += 1
            performance.total_time += end - start
            performance.total_mem += peak

        return result

    return wrapper


performance.counter = 0
performance.total_time = 0
performance.total_mem = 0
