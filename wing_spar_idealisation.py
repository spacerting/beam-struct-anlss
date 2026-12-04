from beam_analysis.beam import RectangularSection, simply_supported_central_load, bending_stress
section = RectangularSection(width_m=0.04, height_m=0.08)
response = simply_supported_central_load(1200, 1.5, 70e9, section.second_moment_area())
print(response)
print("Bending stress (Pa):", bending_stress(response["max_bending_moment_nm"], section.section_modulus()))
