import time
import tracemalloc
from functools import wraps


def performance(func):
    """Measure the running time and the peak memory usage of a function."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        tracemalloc.start()
        start_time = time.perf_counter()

        result = func(*args, **kwargs)

        elapsed_time = time.perf_counter() - start_time
        _, peak_memory = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        # Statistics are shared by all of the decorated functions.
        performance.counter += 1
        performance.total_time += elapsed_time
        performance.total_mem += peak_memory
        return result

    return wrapper


performance.counter = 0
performance.total_time = 0.0
performance.total_mem = 0
