import area

plot = area.acres_to_sq_m(0.5)
classrooms = 4 * 66
computer_labs = 2 * 75
library = 150
seminar_hall = 132
faculty_rooms = 8 * 12
office = 60

required = (classrooms + computer_labs + library
            + seminar_hall + faculty_rooms + office)
free = plot - required
acres = area.sq_m_to_acres(free)
gunthas = area.acres_to_gunthas(acres)

print(f"Plot area: {plot:.2f} sq. m")
print(f"Infrastructure area: {required} sq. m")
print(f"Free space: {free:.2f} sq. m")
print(f"Free space in acres: {acres:.3f}")
print(f"Free space in gunthas: {gunthas:.2f}")
