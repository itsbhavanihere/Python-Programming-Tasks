def vehicle_average(distance, litres):
    if litres == 0:
        return -1
    return distance / litres

distance = float(input("Distance travelled (km): "))
litres = float(input("Fuel used (litres): "))
average = vehicle_average(distance, litres)

if average == -1:
    print("Fuel used cannot be zero.")
else:
    print(f"Vehicle average: {average:.2f} km/litre")
