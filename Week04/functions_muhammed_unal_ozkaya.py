custom_power = lambda x=0, /, e=1: x**e


def custom_equation(
    x: int = 0, y: int = 0, /, a: int = 1, b: int = 1, *, c: int = 1
) -> float:
  """Calculates a custom equation using the given integer parameters.

    :param x: First base integer (positional-only).
    :param y: Second base integer (positional-only).
    :param a: First exponent integer.
    :param b: Second exponent integer.
    :param c: Divisor integer (keyword-only).
    :return: The calculated result as a float.
    """
  if not all(isinstance(val, int) for val in (x, y, a, b, c)):
    raise TypeError("All arguments must be integers.")
  return (x**a + y**b) / c


def fn_w_counter() -> (int, dict[str, int]):
  if not hasattr(fn_w_counter, "counter"):
    fn_w_counter.counter = 0
  fn_w_counter.counter += 1
  return fn_w_counter.counter, {__name__: fn_w_counter.counter}
