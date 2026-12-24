# custom_power
custom_power = lambda x=0, /, e=1: x ** e


# custom_equation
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
    Calculates the custom equation.

    :param x: First number.
    :param y: Second number.
    :param a: First exponent.
    :param b: Second exponent.
    :param c: Divisor.
    :returns: The result of the equation.
    :rtype: float
    """
    return (x ** a + y ** b) / c


# fn_w_counter
def fn_w_counter() -> (int, dict[str, int]):
    fn_w_counter.counter += 1
    fn_w_counter.callers[__name__] = fn_w_counter.counter

    return fn_w_counter.counter, fn_w_counter.callers.copy()


fn_w_counter.counter = 0
fn_w_counter.callers = {}


# Examples
if __name__ == "__main__":
    print(custom_power(2))
    print(custom_power(2, 3))
    print(custom_power(2, e=2))

    print(custom_equation(2, 3))
    print(custom_equation(2, 3, 2))
    print(custom_equation(2, 3, 2, 3))
    print(custom_equation(3, 5, a=2, b=3, c=4))
    print(custom_equation(3, 5, 2, b=3, c=4))
    print(custom_equation(3, 5, 2, 3, c=4))

    for i in range(10):
        fn_w_counter()

    print(fn_w_counter())
