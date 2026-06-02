"""Tests for the unit conversion module."""

import pytest

from src.converters.units import (
    cm_to_inches,
    feet_to_meters,
    gallons_to_liters,
    inches_to_cm,
    kg_to_pounds,
    km_to_miles,
    liters_to_gallons,
    meters_to_feet,
    miles_to_km,
    pounds_to_kg,
)


class TestMilesKm:
    def test_miles_to_km(self):
        assert miles_to_km(1) == pytest.approx(1.60934)

    def test_km_to_miles(self):
        assert km_to_miles(1.60934) == pytest.approx(1)

    def test_zero_miles(self):
        assert miles_to_km(0) == 0

    def test_roundtrip(self):
        assert km_to_miles(miles_to_km(5)) == pytest.approx(5)


class TestPoundsKg:
    def test_pounds_to_kg(self):
        assert pounds_to_kg(1) == pytest.approx(0.453592)

    def test_kg_to_pounds(self):
        assert kg_to_pounds(0.453592) == pytest.approx(1)

    def test_roundtrip(self):
        assert kg_to_pounds(pounds_to_kg(10)) == pytest.approx(10)


class TestInchesCm:
    def test_inches_to_cm(self):
        assert inches_to_cm(1) == pytest.approx(2.54)

    def test_cm_to_inches(self):
        assert cm_to_inches(2.54) == pytest.approx(1)

    def test_zero(self):
        assert inches_to_cm(0) == 0


class TestGallonsLiters:
    def test_gallons_to_liters(self):
        assert gallons_to_liters(1) == pytest.approx(3.78541)

    def test_liters_to_gallons(self):
        assert liters_to_gallons(3.78541) == pytest.approx(1)

    def test_roundtrip(self):
        assert liters_to_gallons(gallons_to_liters(7)) == pytest.approx(7)


class TestFeetMeters:
    def test_feet_to_meters(self):
        assert feet_to_meters(1) == pytest.approx(0.3048)

    def test_meters_to_feet(self):
        assert meters_to_feet(0.3048) == pytest.approx(1)

    def test_roundtrip(self):
        assert meters_to_feet(feet_to_meters(100)) == pytest.approx(100)
