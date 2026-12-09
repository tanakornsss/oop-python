def is_palindrome(n):
    s = str(n)
    # Check if reverse string matches the original string
    return s == s[::-1]

def main():
    try:
        lo, hi = map(int, input().split())
    except (ValueError, EOFError):
        print("Invalid")
        return

    best = -1
    best_x = best_y = 0

    for x in range(lo, hi + 1):
        for y in range(x, hi + 1):
            p = x * y
            if p > best and is_palindrome(p):
                best, best_x, best_y = p, x, y

    if best == -1:
        print("None")
    else:
        print(f"{best} = {best_x} x {best_y}")

main()
