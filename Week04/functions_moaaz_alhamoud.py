custom_power = lambda x=0, /, e=1: x**e


def custom_equation(
    x: int = 0, y: int = 0, /, a: int = 1, b: int = 1, *, c: int = 1
) -> float:
    """
    Calculate the result of (x**a + y**b) / c.

    :param x: Base of the first term (positional-only)
    :param y: Base of the second term (positional-only)
    :param a: Exponent of x
    :param b: Exponent of y
    :param c: Divisor of the sum (keyword-only)
    :raises TypeError: If any of the arguments is not an integer
    :return: Result of the equation
    :rtype: float
    """
    arguments = {"x": x, "y": y, "a": a, "b": b, "c": c}
    for name, value in arguments.items():
        if not isinstance(value, int):
            raise TypeError(f"{name} must be an integer")
    return (x**a + y**b) / c


def fn_w_counter() -> (int, dict[str, int]):
    # The counts are stored as a function attribute, so they are kept
    # between the calls without using a global variable.
    calls = fn_w_counter.calls
    if __name__ not in calls:
        calls[__name__] = 0
    calls[__name__] += 1
    return sum(calls.values()), calls


fn_w_counter.calls = {}
