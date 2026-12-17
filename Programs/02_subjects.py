subjects = {
    "BCA": {
        1: ["C Programming", "Mathematics", "Digital Electronics"],
        2: ["Python", "DBMS", "Web Design"]
    },
    "MCA": {
        1: ["Python", "Statistics", "Cloud Computing", "DSA"],
        2: ["Java", "Operating Systems", "Software Engineering"]
    }
}

course = input("Programme (BCA/MCA): ").strip().upper()
semester = input("Semester (1/2): ").strip()
found = False

for programme, semesters in subjects.items():
    for number, papers in semesters.items():
        if programme == course and str(number) == semester:
            found = True
            print(course, "semester", number)
            for paper in papers:
                print("-", paper)

if not found:
    print("Programme or semester not available.")
