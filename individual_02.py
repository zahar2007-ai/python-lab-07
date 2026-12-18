from functools import wraps
from math import isfinite


def divide(a, b):
    """Вернуть частное конечных чисел или None при ошибке."""
    for value in (a, b):
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            return None
        if isinstance(value, float) and not isfinite(value):
            return None
    if b == 0:
        return None
    try:
        result = a / b
    except OverflowError:
        return None
    return result if isfinite(result) else None


def round_result(digits=2):
    """Создать декоратор для точности от нуля до шести знаков."""
    if not isinstance(digits, int) or isinstance(digits, bool) or not 0 <= digits <= 6:
        return None

    def decorate(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            if result is None:
                return None
            return round(result, digits)

        return wrapper

    return decorate


def main():
    rounded = round_result()(divide)
    precise = round_result(4)(divide)
    print(divide(1, 3), rounded(1, 3), precise(a=1, b=3))
    assert rounded(1, 3) == 0.33
    assert precise(a=1, b=3) == 0.3333
    assert rounded(5, 0) is None
    assert rounded("7", 3) is None
    assert rounded(1, b=None) is None
    assert rounded(True, 2) is None
    assert rounded(1, float("inf")) is None
    assert rounded.__name__ == divide.__name__
    assert rounded.__doc__ == divide.__doc__
    assert round_result(7) is None
    events = []

    @round_result(2)
    def measured(a, b):
        events.append((a, b))
        return divide(a, b)

    assert measured(1, 3) == 0.33
    assert measured(1, b=0) is None
    assert events == [(1, 3), (1, 0)]
    print(events)


if __name__ == "__main__":
    raise SystemExit(main())
