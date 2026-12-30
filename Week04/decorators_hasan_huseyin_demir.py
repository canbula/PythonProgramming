from functools import wraps
from time import perf_counter
import tracemalloc


def performance(function):
    """Accumulate call count, elapsed time and peak allocation in bytes."""
    @wraps(function)
    def wrapper(*args, **kwargs):
        was_tracing = tracemalloc.is_tracing()
        if not was_tracing:
            tracemalloc.start()
        start_memory, start_peak = tracemalloc.get_traced_memory()
        start_time = perf_counter()
        try:
            return function(*args, **kwargs)
        finally:
            elapsed = perf_counter() - start_time
            current, peak = tracemalloc.get_traced_memory()
            # Count memory growth, including temporary allocations.
            growth = max(current - start_memory, peak - start_peak, 0)
            if not was_tracing:
                tracemalloc.stop()
            performance.counter += 1
            performance.total_time += elapsed
            performance.total_mem += growth
    return wrapper


performance.counter = 0
performance.total_time = 0.0
performance.total_mem = 0
