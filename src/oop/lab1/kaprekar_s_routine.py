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

def convert_digit_int(digits: list[int]) -> int:
    return digits[0] * 1000 + digits[1] * 100 + digits[2] * 10 + digits[3]

def get_sorted_max_min(digits: list[int]) -> tuple[list[int], list[int]]:
    sorted_max = sorted(digits, reverse=True)
    sorted_min = sorted(digits)

    return (sorted_max, sorted_min)

def print_digits(digits: list[int]) -> str:
    return "".join(str(d) for d in digits)

def main():
    input_num = int(input())

    iter = 0
    diff = input_num
    while diff != 6174:
        digits = digitize_num(diff)

        digit_a, digit_b = get_sorted_max_min(digits)
        num_max, num_min = convert_digit_int(digit_a), convert_digit_int(digit_b)

        diff = num_max - num_min
        print(f"{print_digits(digit_a)} - {print_digits(digit_b)} = {diff}")

        iter += 1

    print(f"Steps: {iter}")

if __name__ == "__main__":
    main()
