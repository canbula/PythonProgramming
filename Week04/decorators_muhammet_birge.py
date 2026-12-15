import time
import tracemalloc


def performance(func):
    """
    Decorator that measures the run time and memory usage of a function.

    Statistics are stored as attributes of the decorator itself:
    performance.counter    -> number of calls
    performance.total_time -> total run time in seconds
    performance.total_mem  -> total peak memory in bytes
    """
    def wrapper(*args, **kwargs):
        tracemalloc.start()
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        _, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        performance.counter += 1
        performance.total_time += end - start
        performance.total_mem += peak
        return result

    return wrapper


performance.counter = 0
performance.total_time = 0
performance.total_mem = 0
