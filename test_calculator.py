from calculator import add, subtract


def test_add_positive_numbers():
    assert add(10, 5) == 15


def test_add_negative_numbers():
    assert add(-3, -2) == -5


def test_subtract_positive_numbers():
    assert subtract(10, 5) == 5


def test_subtract_negative_result():
    assert subtract(5, 10) == -5
