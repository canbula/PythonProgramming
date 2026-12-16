custom_power = lambda x=0, /, e=1: x ** e


def custom_equation(
    x: int = 0, y: int = 0, /, a: int = 1, b: int = 1, *, c: int = 1
) -> float:
    """
    Calculates (x**a + y**b) / c.

    :param x: First base, positional-only
    :param y: Second base, positional-only
    :param a: Exponent of x
    :param b: Exponent of y
    :param c: Divisor, keyword-only
    :return: Result of the equation as a float
    """
    for value in (x, y, a, b, c):
        if not isinstance(value, int):
            raise TypeError("All arguments must be integers")
    return (x ** a + y ** b) / c


def fn_w_counter() -> (int, dict[str, int]):
    fn_w_counter.total += 1
    callers = fn_w_counter.callers
    callers[__name__] = callers.get(__name__, 0) + 1
    return fn_w_counter.total, callers


fn_w_counter.total = 0
fn_w_counter.callers = {}
