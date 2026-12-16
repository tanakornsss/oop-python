def _get_digits(n: int) -> list[int]:

    digits = []

    curr = n # Current number being processed
    while True:
        div, mod = divmod(curr, 10)

        # Stop when division and mod result hits 0 (Done)
        if div == 0 and mod == 0:
            break

        digits.append(mod)

        # Set next number to be processed
        curr = div

    return digits[::-1]

def digitize_num(n: int) -> list[int]:
    # Put number in a digit of 4
    # If the number sent does not have the digit of 4, add 0 until it has 4 digit

    if n <= 0:
        print("Invalid")
        exit()

    num_digits = _get_digits(n)
    digit_cnt = len(num_digits)

    delta_cnt = 4 - digit_cnt

    if delta_cnt < 0:
        print("Invalid")
        exit()

    for _ in range(delta_cnt):
        num_digits.insert(0, 0)

    if num_digits[0] == num_digits[1] == num_digits[2] == num_digits[3]:
        print("Invalid")
        exit()

    return num_digits

def get_sorted_max_min(digits: list[int]) -> tuple[list[int], list[int]]:
    sorted_max = sorted(digits, reverse=True)
    sorted_min = sorted(digits)

    return (sorted_max, sorted_min)

def main():
    input_num = int(input())
    digits = digitize_num(input_num)

    get_sorted_max_min(digits)

if __name__ == "__main__":
    main()
