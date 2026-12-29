custom_power = lambda x=0, /, e=1: x ** e


def custom_equation(
    x: int = 0,
    y: int = 0,
    /,
    a: int = 1,
    b: int = 1,
    *,
    c: int = 1
) -> float:
    """
    :param x: First base
    :param y: Second base
    :param a: First exponent
    :param b: Second exponent
    :param c: Divisor
    :return: Result of the equation
    """
    if not all(type(n) is int for n in (x, y, a, b, c)):
        raise TypeError("All arguments must be integers")

    return (x ** a + y ** b) / c


count = 0


def fn_w_counter() -> (int, dict[str, int]):
    global count
    count += 1
    return count, {__name__: count}
