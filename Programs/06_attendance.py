attendance = ["Amit", "", "Sara", "XYZ", "Neha"]
name = input("Student name: ").strip()

for student in attendance:
    if not student:
        continue
    if student.lower() == name.lower():
        print(student, "is present.")
        break
else:
    print(name, "is absent.")
