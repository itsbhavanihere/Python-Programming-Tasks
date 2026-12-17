def terms():
    answer = input("Accept terms and conditions? (yes/no): ")
    while answer.strip().lower() not in ("yes", "no"):
        answer = input("Please enter yes or no: ")
    return answer.strip().lower() == "yes"

users = int(input("Number of users: "))
accepted = 0

for number in range(1, users + 1):
    print("User", number)
    if terms():
        accepted += 1
        print("Terms accepted.")
    else:
        print("Terms rejected.")

print("Accepted:", accepted, "out of", users)
