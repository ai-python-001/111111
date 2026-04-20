from datetime import datetime, timedelta, date

def now():
    return datetime.now()

def today():
    return date.today()

def format_date(dt, fmt="%Y-%m-%d"):
    return dt.strftime(fmt)

def parse_date(s, fmt="%Y-%m-%d"):
    return datetime.strptime(s, fmt)

def days_between(d1, d2):
    return abs((d2 - d1).days)

def add_days(dt, days):
    return dt + timedelta(days=days)

def is_weekend(dt):
    return dt.weekday() >= 5

def age(birthdate):
    today = date.today()
    return today.year - birthdate.year - (
        (today.month, today.day) < (birthdate.month, birthdate.day)
    )

def start_of_month(dt):
    return dt.replace(day=1)

def end_of_month(dt):
    next_month = dt.replace(day=28) + timedelta(days=4)
    return next_month - timedelta(days=next_month.day)


if __name__ == "__main__":
    print(format_date(now()))
    print(is_weekend(now()))
    print(add_days(today(), 7))
    print(age(date(1990, 6, 15)))
