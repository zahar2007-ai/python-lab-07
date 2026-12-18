from inspect import getgeneratorstate


def chain_batches(batches):
    """Выдать числа пакета или один None при ошибке в пакете."""
    for batch in batches:
        if not isinstance(batch, list) or not all(
            isinstance(x, int) and not isinstance(x, bool) for x in batch
        ):
            yield None
        else:
            yield from batch


def main():
    source = iter([[1, 2], [], [3]])
    stream = chain_batches(source)
    print(getgeneratorstate(stream))
    print(next(stream), getgeneratorstate(stream))
    print(list(stream), getgeneratorstate(stream))
    assert next(stream, "конец") == "конец"
    for batches, expected in [([], []), ([[]], []), ([[1], [1]], [1, 1]),
                              ([[1, True], [2]], [None, 2]), (["x"], [None])]:
        actual = list(chain_batches(batches))
        print(batches, actual)
        assert actual == expected


if __name__ == "__main__":
    raise SystemExit(main())
