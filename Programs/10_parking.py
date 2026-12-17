vehicles = int(input("Number of vehicles: "))
slots = list(range(35, 50))

for number in range(1, vehicles + 1):
    if number <= len(slots):
        print(f"Vehicle {number:2} - Lot A, slot {slots[number - 1]}")
    else:
        print(f"Vehicle {number:2} - Lot A is full.")
