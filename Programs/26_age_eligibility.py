from datetime import date
from calendar import monthrange

def add_months(start, count):
    years, month = divmod(start.month - 1 + count, 12)
    year = start.year + years
    last_day = monthrange(year, month + 1)[1]
    return date(year, month + 1, min(start.day, last_day))

birth = date.fromisoformat(input("Date of birth (YYYY-MM-DD): "))
today = date.today()
if birth > today:
    raise SystemExit("Date of birth cannot be in the future.")

count = (today.year - birth.year) * 12 + today.month - birth.month
if add_months(birth, count) > today:
    count -= 1

years, months = divmod(count, 12)
days = (today - add_months(birth, count)).days
print(f"Age: {years} years, {months} months, {days} days")
print("Voting:", "Eligible" if years >= 18 else "Not eligible")

limits = {"State Government": 58, "Teaching": 60,
          "Vice Principal": 65, "Vice Chancellor": 70}
for job, age in limits.items():
    retirement = add_months(birth, age * 12)
    if today >= retirement:
        print(job, "- Retirement age reached")
    else:
        print(job, "- Retirement at", age, "on", retirement)
