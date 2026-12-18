from functools import wraps
from time import perf_counter


def timed(label):
    """Измерять длительность вызова даже при исключении."""
    def decorate(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            start = perf_counter()
            try:
                return func(*args, **kwargs)
            finally:
                print(f"{label}: {perf_counter() - start:.6f} с")

        return wrapper

    return decorate


@timed("Вычисление отношения")
def ratio(numerator, denominator):
    """Вернуть частное двух чисел."""
    return numerator / denominator


def main():
    result = ratio(9, denominator=3)
    print("Результат:", result)
    assert result == 3.0
    assert ratio.__name__ == "ratio"
    assert ratio.__doc__ == "Вернуть частное двух чисел."
    try:
        ratio(9, denominator=0)
    except ZeroDivisionError:
        print("Ошибка деления дошла до вызывающего кода")
    else:
        raise AssertionError("Ожидалось деление на ноль")


if __name__ == "__main__":
    raise SystemExit(main())
