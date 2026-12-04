from dataclasses import dataclass

@dataclass(frozen=True)
class RectangularSection:
    width_m: float
    height_m: float

    def second_moment_area(self) -> float:
        if self.width_m <= 0 or self.height_m <= 0:
            raise ValueError("Section dimensions must be positive.")
        return self.width_m*self.height_m**3/12

    def section_modulus(self) -> float:
        return self.second_moment_area()/(self.height_m/2)

def simply_supported_central_load(load_n: float, span_m: float, youngs_modulus_pa: float,
                                  second_moment_m4: float) -> dict:
    if min(load_n, span_m, youngs_modulus_pa, second_moment_m4) <= 0:
        raise ValueError("All inputs must be positive.")
    max_moment = load_n*span_m/4
    max_deflection = load_n*span_m**3/(48*youngs_modulus_pa*second_moment_m4)
    return {"max_bending_moment_nm": max_moment, "max_deflection_m": max_deflection}

def bending_stress(max_moment_nm: float, section_modulus_m3: float) -> float:
    if max_moment_nm < 0 or section_modulus_m3 <= 0:
        raise ValueError("Moment must be non-negative and section modulus positive.")
    return max_moment_nm/section_modulus_m3
