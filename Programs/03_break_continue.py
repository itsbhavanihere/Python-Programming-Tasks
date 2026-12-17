marks = [45, -3, 60, 72, -8, 0, 90]
total = 0

for mark in marks:
    if mark < 0:
        print("Skipping invalid mark:", mark)
        continue
    if mark == 0:
        print("Zero found. Stopping the loop.")
        break
    total += mark

print("Total of valid marks:", total)
