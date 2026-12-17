def category(aqi):
    if aqi <= 50:
        return "Good"
    if aqi <= 100:
        return "Satisfactory"
    if aqi <= 200:
        return "Moderate"
    if aqi <= 300:
        return "Poor"
    if aqi <= 400:
        return "Very Poor"
    return "Severe"

cities = ["Pune", "Mumbai", "Nashik"]
total = 0

for city in cities:
    aqi = int(input(f"Enter AQI for {city}: "))
    while not 0 <= aqi <= 500:
        aqi = int(input("Enter a value from 0 to 500: "))
    print(city, "-", category(aqi))
    total += aqi

average = total / len(cities)
print(f"Average AQI: {average:.2f} ({category(average)})")
