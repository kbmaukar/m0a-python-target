from doubling import double


def test_doubles_positive_integer() -> None:
    assert double(3) == 6


def test_doubles_zero() -> None:
    assert double(0) == 0


def test_doubles_negative_integer() -> None:
    assert double(-3) == -6
