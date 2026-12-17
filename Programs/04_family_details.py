count = int(input("Number of family members: "))
while count < 1:
    count = int(input("Enter a positive number: "))

members = []
for i in range(count):
    name = input(f"Member {i + 1} name: ")
    age = int(input("Age in years: "))
    members.append((name, age))

print("Family details")
i = 0
while i < count:
    name, age = members[i]
    print(f"{i + 1}. {name} - {age} years")
    i += 1
