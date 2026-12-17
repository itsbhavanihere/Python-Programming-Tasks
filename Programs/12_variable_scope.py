course = "FYMCA"

def show_result(name, marks):
    total = sum(marks)
    average = total / len(marks)
    print(course, "-", name)
    print("Marks:", marks)
    print(f"Total: {total}, Average: {average:.2f}")

students = [
    ["Riya", [72, 65, 80]],
    ["Karan", [88, 91, 79]],
    ["Sana", [55, 60, 58]]
]

for name, marks in students:
    show_result(name, marks)
