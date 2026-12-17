from datetime import date
from calendar import monthrange

birth = date.fromisoformat(input("Date of birth (YYYY-MM-DD): "))
today = date.today()

def birthday(year):
    last_day = monthrange(year, birth.month)[1]
    return date(year, birth.month, min(birth.day, last_day))

if birth > today:
    print("Date of birth cannot be in the future.")
else:
    upcoming = birthday(today.year)
    if upcoming < today:
        upcoming = birthday(today.year + 1)
    print("Date of birth:", birth)
    print("Next birthday:", upcoming)
    print("Days remaining:", (upcoming - today).days)
