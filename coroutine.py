from inspect import getgeneratorstate


class ResetStats(Exception):
    """Сигнал сброса накопленных измерений."""


def running_stats(events):
    """Принимать измерения до None, вернуть число и сумму."""
    count = total = 0
    try:
        while True:
            try:
                value = yield count, total
            except ResetStats:
                count = total = 0
                continue
            if value is None:
                return count, total
            count += 1
            total += value
    finally:
        events.append("сеанс завершён")


def main():
    events = []
    stream = running_stats(events)
    print(getgeneratorstate(stream))
    print(next(stream))
    print(stream.send(5))
    print(stream.send(-2))
    print(stream.throw(ResetStats()))
    print(stream.send(7))
    try:
        stream.send(None)
    except StopIteration as end:
        print("Итог:", end.value)
        assert end.value == (1, 7)
    else:
        raise AssertionError("Сеанс не завершён")
    assert events == ["сеанс завершён"]
    second = running_stats(events)
    next(second)
    second.send(100)
    second.close()
    assert next(second, "конец") == "конец"
    assert events == ["сеанс завершён"] * 2
    print(events)


if __name__ == "__main__":
    raise SystemExit(main())
