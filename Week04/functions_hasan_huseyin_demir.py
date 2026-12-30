custom_power = lambda x=0, /, e=1: x ** e


def custom_equation(x: int = 0, y: int = 0, /, a: int = 1,
                    b: int = 1, *, c: int = 1) -> float:
    """Calculate the sum of two powers divided by c.

    :param x: First base.
    :param y: Second base.
    :param a: Exponent for x.
    :param b: Exponent for y.
    :param c: Divisor.
    :return: The calculated value as a float.
    """
    for name, value in zip(('x', 'y', 'a', 'b', 'c'), (x, y, a, b, c)):
        if type(value) is not int:
            raise TypeError(f'{name} must be an integer')
    return (x ** a + y ** b) / c


def fn_w_counter() -> (int, dict[str, int]):
    """Track the total function calls and counts under this module name."""
    fn_w_counter.total += 1
    fn_w_counter.counts[__name__] = fn_w_counter.counts.get(__name__, 0) + 1
    return fn_w_counter.total, fn_w_counter.counts.copy()


fn_w_counter.total = 0
fn_w_counter.counts = {}
