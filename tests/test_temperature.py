"""Tests for the temperature conversion module."""

import pytest

from src.converters.temperature import (
    celsius_to_fahrenheit,
    celsius_to_kelvin,
    fahrenheit_to_celsius,
    fahrenheit_to_kelvin,
    kelvin_to_celsius,
    kelvin_to_fahrenheit,
)


class TestCelsiusToFahrenheit:
    def test_freezing_point(self):
        assert celsius_to_fahrenheit(0) == 32

    def test_boiling_point(self):
        assert celsius_to_fahrenheit(100) == 212

    def test_negative(self):
        assert celsius_to_fahrenheit(-40) == -40

    def test_body_temperature(self):
        assert pytest.approx(celsius_to_fahrenheit(37), rel=1e-2) == 98.6


class TestFahrenheitToCelsius:
    def test_freezing_point(self):
        assert fahrenheit_to_celsius(32) == 0

    def test_boiling_point(self):
        assert fahrenheit_to_celsius(212) == 100

    def test_negative(self):
        assert fahrenheit_to_celsius(-40) == -40


class TestCelsiusToKelvin:
    def test_zero_celsius(self):
        assert celsius_to_kelvin(0) == 273.15

    def test_absolute_zero(self):
        assert celsius_to_kelvin(-273.15) == 0

    def test_below_absolute_zero_raises(self):
        with pytest.raises(ValueError, match="absolute zero"):
            celsius_to_kelvin(-300)


class TestKelvinToCelsius:
    def test_zero_kelvin(self):
        assert kelvin_to_celsius(0) == -273.15

    def test_positive(self):
        assert kelvin_to_celsius(373.15) == pytest.approx(100)

    def test_negative_kelvin_raises(self):
        with pytest.raises(ValueError, match="negative"):
            kelvin_to_celsius(-1)


class TestFahrenheitToKelvin:
    def test_freezing_point(self):
        assert fahrenheit_to_kelvin(32) == pytest.approx(273.15)

    def test_absolute_zero(self):
        assert fahrenheit_to_kelvin(-459.67) == pytest.approx(0, abs=0.01)


class TestKelvinToFahrenheit:
    def test_zero_kelvin(self):
        assert kelvin_to_fahrenheit(0) == pytest.approx(-459.67)

    def test_boiling_point(self):
        assert kelvin_to_fahrenheit(373.15) == pytest.approx(212)
