text = input("Enter a string: ")
letter = input("Character to find: ")
while len(letter) != 1:
    letter = input("Enter one character: ")

for index in range(len(text)):
    if text[index] == letter:
        print("First matching index:", index)
        break
else:
    print("Character not found.")

print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("Title case:", text.title())
print("Length:", len(text))
print("Occurrences:", text.count(letter))
