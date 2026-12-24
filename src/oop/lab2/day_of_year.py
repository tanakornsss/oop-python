def is_leap(year: int) -> bool:
    if year % 4 == 0:
        if year % 100 == 0:
                return year % 400 == 0
        else:
            return True
    else:
        return False


def day_of_year(day: int, month: int, year: int) -> int:
    # List of day in each months
    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if is_leap(year):
        days_in_month[1] = 29
    total_days = sum(days_in_month[:month-1]) + day
    return total_days
