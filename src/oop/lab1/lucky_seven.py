def is_lucky(x: int) -> bool:

    digits = []

    # Extract units
    curr = x # Current number being processed
    while True:
        div, mod = divmod(curr, 10)

        # Stop when division and mod result hits 0 (Done)
        if div == 0 and mod == 0:
            break

        digits.append(mod)

        # Set next number to be processed
        curr = div

    has_lucky = False
    for digit in digits:
        if digit == 7:
            has_lucky = True
            break

    return bool((x % 7 == 0 or has_lucky) and x % 5 != 0)

def main():
    try:
        a, b = map(int, input().split())
    except (ValueError, EOFError):
        print("Invalid")
        return

    a, b = min(a, b), max(a, b)

    results = []
    for num in range(a, b + 1):
        if is_lucky(num):
            results.append(num)

    res_size = len(results)
    for index, n in enumerate(results):
        print(n, end="")
        if index != res_size - 1:
            print(",", end="")

    print(f" Total: {res_size}")

if __name__ == "__main__":
    main()
