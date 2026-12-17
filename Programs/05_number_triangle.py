rows = int(input("Number of rows: "))

for row in range(1, rows + 1):
    for column in range(row):
        print(row, end=" ")
    print()
