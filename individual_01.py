def valid_number(x):
    """Проверить числовой тип и предел модуля."""
    return isinstance(x, (int, float)) and not isinstance(x, bool) and abs(x) <= 10**6


def make_linear(scale, offset):
    """Создать линейное преобразование либо вернуть None."""
    if not valid_number(scale) or not valid_number(offset):
        return None

    def linear(value):
        if not valid_number(value):
            return None
        return scale * value + offset

    return linear


def main():
    first = make_linear(2, 3)
    second = make_linear(-1, 0)
    values = [first(4), second(4), first(0), second(-2), first(True)]
    print(values)
    assert values == [11, -4, 3, 2, None]
    assert make_linear(1, "0") is None
    assert first(4) == 11


if __name__ == "__main__":
    raise SystemExit(main())
