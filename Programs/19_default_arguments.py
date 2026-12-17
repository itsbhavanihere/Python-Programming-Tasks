def count_numbers(start, end=5):
    for number in range(start, end + 1):
        print(number, end=" ")
    print()

def greet(name, message="Welcome"):
    print(message, name)

print("Default ending number:")
count_numbers(1)
print("Custom ending number:")
count_numbers(3, 8)
greet("Bhavani")
greet("Bhavani", "Good morning")
