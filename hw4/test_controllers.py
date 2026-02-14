import pytest
from controller import calc_sum

@pytest.mark.parametrize('a, b, expected', [(0, 0, 0), (0, 5, 5), (5, 0, 5), (-5, 5, 0), (6, 8, 14), (None, 2, None), (2, None, None)])
def test_calc_sum(a: int, b: int, expected: int) -> None:
    result = calc_sum(a, b)
    assert result == expected