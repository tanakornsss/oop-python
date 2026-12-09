t_in, t_out = input().split()

def to_minutes(t):
    parts = t.split(":")
    if len(parts) != 2:
        return None
    h, m = parts
    if not (h.isascii() and h.isdigit() and m.isascii() and m.isdigit()):
        return None
    h, m = int(h), int(m)
    if m > 59:
        return None
    return h * 60 + m

start = to_minutes(t_in)
end = to_minutes(t_out)

OPEN, CLOSE = 7 * 60, 23 * 60

if (start is None or end is None
        or not (OPEN <= start <= CLOSE)
        or not (OPEN <= end <= CLOSE)
        or end < start):
    print("Invalid")
else:
    T = end - start
    hours, minutes = divmod(T, 60)
    H = (T + 59) // 60

    if T <= 15:
        fee = 0
    elif H <= 3:
        fee = 10 * H
    elif H <= 6:
        fee = 30 + 20 * (H - 3)
    else:
        fee = 200
    print(f"Duration: {hours} hr {minutes} min")
    print(f"Fee: {fee} Baht")
