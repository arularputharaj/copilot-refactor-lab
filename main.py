"""Small collection of basic list and numeric helpers."""


def bubble_sort(values):
    """Return a new list containing the values sorted in ascending order.

    Args:
        values: An iterable of comparable values.

    Returns:
        A new list containing the values in ascending order.

    The input iterable is not modified. Sorting stops early when a pass
    performs no swaps, so already sorted values require less work.
    """
    result = list(values)
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break
    return result


def sum_of_squares(numbers):
    """Return the sum of the squares of the supplied numbers.

    Args:
        numbers: An iterable of numeric values.

    Returns:
        The sum of each number raised to the second power.
    """
    return sum(number**2 for number in numbers)