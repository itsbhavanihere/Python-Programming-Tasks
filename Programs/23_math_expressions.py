import math
import sys

print("Examples of built-in modules:")
print(", ".join(sys.builtin_module_names[:6]))

h = 6.62607015e-34
c = 299792458
wavelength = 500e-9
speed_in_glass = 2e8

circumference = 2 * math.pi * 7
energy = h * c / wavelength
index = c / speed_in_glass

print(f"1. Circumference for radius 7: {circumference:.2f}")
print("2. Square root of 144:", math.sqrt(144))
print("3. 2 raised to 10:", math.pow(2, 10))
print(f"4. Photon energy at 500 nm: {energy:.3e} J")
print(f"5. Refractive index of glass: {index:.3f}")
