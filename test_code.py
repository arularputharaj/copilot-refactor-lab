import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([], []),
        ([1], [1]),
        ([3, 1, 2], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 3, 1, 2, 1], [1, 1, 2, 3, 3]),
        ((4, 2, 5, 1, 3), [1, 2, 3, 4, 5]),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_does_not_modify_input():
    values = [3, 1, 2]

    bubble_sort(values)

    assert values == [3, 1, 2]


def test_bubble_sort_accepts_a_generator():
    values = (value for value in [5, 2, 4, 1, 3])

    assert bubble_sort(values) == [1, 2, 3, 4, 5]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([], 0),
        ([1, 2, 3], 14),
        ([0, 4, -3], 25),
        ((2, 2, 2), 12),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected


def test_sum_of_squares_accepts_a_generator():
    numbers = (number for number in [1, 2, 3, 4])

    assert sum_of_squares(numbers) == 30
