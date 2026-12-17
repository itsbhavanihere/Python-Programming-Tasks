from datetime import datetime, timedelta

def read_time(prompt):
    return datetime.strptime(input(prompt), "%H:%M")

start = datetime.strptime("09:30", "%H:%M")
report = read_time("Reporting time (HH:MM): ")
logout = read_time("Logout time (HH:MM): ")

if report <= start:
    print("On time. Time before start:", start - report)
else:
    print("Late by:", report - start)

if logout < report:
    logout += timedelta(days=1)

print("Time spent at work:", logout - report)
