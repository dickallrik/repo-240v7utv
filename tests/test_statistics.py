"""Tests for the statistics module."""

import pytest

from src.mathlib.statistics import (
    mean,
    median,
    percentile,
    standard_deviation,
    variance,
)


class TestMean:
    def test_basic(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single_value(self):
        assert mean([42]) == 42

    def test_negative_values(self):
        assert mean([-1, -2, -3]) == pytest.approx(-2.0)

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            mean([])


class TestMedian:
    def test_odd_length(self):
        assert median([3, 1, 2]) == 2

    def test_even_length(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single_value(self):
        assert median([7]) == 7

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            median([])

    def test_already_sorted(self):
        assert median([10, 20, 30, 40, 50]) == 30


class TestVariance:
    def test_uniform(self):
        assert variance([5, 5, 5]) == 0

    def test_basic(self):
        assert variance([1, 2, 3, 4, 5]) == pytest.approx(2.0)

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            variance([])


class TestStandardDeviation:
    def test_basic(self):
        assert standard_deviation([1, 2, 3, 4, 5]) == pytest.approx(2.0**0.5)

    def test_uniform(self):
        assert standard_deviation([3, 3, 3]) == 0


class TestPercentile:
    def test_50th(self):
        assert percentile([1, 2, 3, 4, 5], 50) == 3

    def test_0th(self):
        assert percentile([1, 2, 3], 0) == 1

    def test_100th(self):
        assert percentile([1, 2, 3], 100) == 3

    def test_25th(self):
        assert percentile([1, 2, 3, 4], 25) == pytest.approx(1.75)

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            percentile([], 50)

    def test_out_of_range_raises(self):
        with pytest.raises(ValueError, match="between"):
            percentile([1, 2, 3], 101)

    def test_negative_percentile_raises(self):
        with pytest.raises(ValueError, match="between"):
            percentile([1, 2, 3], -1)
