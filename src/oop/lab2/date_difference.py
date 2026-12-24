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

def day_in_year(year: int) -> int:
    return day_of_year(31, 12, year)

def date_diff(date1: str, date2: str) -> int:
    day1 = list(map(int, date1.split("-")))
    day2 = list(map(int, date2.split("-")))

    day_diff = 0
    if day1[2] == day2[2]:
        day_diff = (day_of_year(day2[0], day2[1], day2[2])) - (day_of_year(day1[0], day1[1], day2[2])) + 1
    elif (day2[2] - day1[2]) == 1:
        day_diff = ((day_in_year(day2[2])) - (day_in_year(day2[2]) - day_of_year(day2[0], day2[1], day2[2])) + 1) + (day_in_year(day1[2])) - (day_of_year(day1[0], day1[1], day2[2])) + 1
    elif (day2[2] - day1[2] > 1):
        day_year_during = []
        for i in range(day1[2] + 1, day2[2]):
            day_year_during.append(day_in_year(i))

        day_diff = ((day_in_year(day2[2])) - (day_in_year(day2[2]) - day_of_year(day2[0], day2[1], day2[2])) + 1) + (day_in_year(day1[2])) - (day_of_year(day1[0], day1[1], day2[2]))

        for i in day_year_during:
            day_diff += i

    return day_diff
