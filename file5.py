from datetime import datetime, date, timedelta

def today():
    return date.today()

def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def days_between(d1, d2):
    return abs((d2 - d1).days)

def add_days(d, n):
    return d + timedelta(days=n)

def is_weekend(d):
    return d.weekday() >= 5

if __name__ == "__main__":
    print(today())
    print(now())
    t = today()
    print(days_between(t, add_days(t, 10)))
    print(is_weekend(t))
