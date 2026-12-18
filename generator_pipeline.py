def read_batches(batches):
    """Последовательно раскрывать пакеты."""
    for batch in batches:
        yield from batch


def above_threshold(values, threshold):
    """Пропускать только значения строго выше порога."""
    for value in values:
        if value > threshold:
            yield value


def main():
    batches = [[18, 22], [], [20, 25, 21]]
    stream = above_threshold(read_batches(batches), 20)
    first = next(stream)
    rest = list(stream)
    print(first, rest, list(stream))
    assert first == 22 and rest == [25, 21]
    assert next(stream, None) is None
    assert next(above_threshold([20, 19], 20), None) is None


if __name__ == "__main__":
    raise SystemExit(main())
