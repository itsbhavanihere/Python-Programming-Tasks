def calculate_fare(km):
    return km * 15

def calculate_tip(fare):
    return fare * 0.10

def show_trip(fare_function, distance):
    fare = fare_function(distance)
    tip = calculate_tip(fare)
    print(f"Trip fare: Rs. {fare:.2f}")
    print(f"Driver tip: Rs. {tip:.2f}")
    print(f"Total: Rs. {fare + tip:.2f}")

distance = float(input("Trip distance (km): "))
fare_function = calculate_fare
show_trip(fare_function, distance)
