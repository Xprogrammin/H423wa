import pytest

def test_example():
    with pytest.raises(ZeroDivisionError):
        1 / 0
