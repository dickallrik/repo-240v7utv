"""Basic statistics functions."""

from typing import List


def mean(numbers: List[float]) -> float:
    """Return the arithmetic mean of a list of numbers.

    Raises:
        ValueError: If the list is empty.
    """
    if not numbers:
        raise ValueError("Cannot compute mean of empty list")
    return sum(numbers) / len(numbers)


def median(numbers: List[float]) -> float:
    """Return the median of a list of numbers.

    Raises:
        ValueError: If the list is empty.
    """
    if not numbers:
        raise ValueError("Cannot compute median of empty list")
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    return sorted_nums[mid]


def variance(numbers: List[float]) -> float:
    """Return the population variance of a list of numbers.

    Raises:
        ValueError: If the list is empty.
    """
    if not numbers:
        raise ValueError("Cannot compute variance of empty list")
    avg = mean(numbers)
    return sum((x - avg) ** 2 for x in numbers) / len(numbers)


def standard_deviation(numbers: List[float]) -> float:
    """Return the population standard deviation."""
    return variance(numbers) ** 0.5


def percentile(numbers: List[float], p: float) -> float:
    """Return the p-th percentile of a list of numbers (0 <= p <= 100).

    Raises:
        ValueError: If the list is empty or p is out of range.
    """
    if not numbers:
        raise ValueError("Cannot compute percentile of empty list")
    if not 0 <= p <= 100:
        raise ValueError("Percentile must be between 0 and 100")
    sorted_nums = sorted(numbers)
    k = (len(sorted_nums) - 1) * (p / 100)
    f = int(k)
    c = f + 1
    if c >= len(sorted_nums):
        return sorted_nums[f]
    return sorted_nums[f] + (k - f) * (sorted_nums[c] - sorted_nums[f])
