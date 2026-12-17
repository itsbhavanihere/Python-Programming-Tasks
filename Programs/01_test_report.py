tests = ["Quiz 1", "Quiz 2", "Lab Test", "Semester Exam", "Viva"]

print("TEST CONDUCT REPORT")
print("-------------------")
for number, test in enumerate(tests, 1):
    print(f"{number}. {test}")
print("Total tests conducted:", len(tests))
