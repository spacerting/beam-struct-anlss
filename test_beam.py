import pytest
from beam_analysis.beam import *

def test_section_properties_positive():
    s = RectangularSection(0.04, 0.08)
    assert s.second_moment_area() > 0
    assert s.section_modulus() > 0

def test_deflection_scales_with_load():
    a = simply_supported_central_load(100, 1, 70e9, 1e-6)
    b = simply_supported_central_load(200, 1, 70e9, 1e-6)
    assert b["max_deflection_m"] == pytest.approx(2*a["max_deflection_m"])

def test_invalid_span():
    with pytest.raises(ValueError):
        simply_supported_central_load(1, 0, 1, 1)
