def to_fahrenheit(c):
    return c * 9 / 5 + 32

def to_centigrade(f):
    return (f - 32) * 5 / 9

c = float(input("Temperature in Centigrade: "))
print(f"Fahrenheit: {to_fahrenheit(c):.2f}")

f = float(input("Temperature in Fahrenheit: "))
print(f"Centigrade: {to_centigrade(f):.2f}")
