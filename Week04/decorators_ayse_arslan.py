import time
import tracemalloc
from functools import wraps


def performance(func):
    @wraps(func)
    def wrapper(*args, **kwargs):

        if not tracemalloc.is_tracing():
            tracemalloc.start()

        tracemalloc.reset_peak()
        before = tracemalloc.get_traced_memory()[0]

        start_time = time.perf_counter()

        result = func(*args, **kwargs)

        end_time = time.perf_counter()

        _, peak = tracemalloc.get_traced_memory()
        elapsed = end_time - start_time
        memory_used = max(0, peak - before)

        wrapper.counter += 1
        wrapper.total_time += elapsed
        wrapper.total_mem += memory_used
        performance.counter += 1
        performance.total_time += elapsed
        performance.total_mem += memory_used

        return result

    wrapper.counter = 0
    wrapper.total_time = 0.0
    wrapper.total_mem = 0

    return wrapper


performance.counter = 0
performance.total_time = 0.0
performance.total_mem = 0
