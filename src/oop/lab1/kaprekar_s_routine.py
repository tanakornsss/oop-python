def get_digits(n: int) -> list[int]:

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

    return digits

def digitize_num(n: int):
    # Put number in a digit of 4
    # If the number sent does not have the digit of 4, add 0 until it has 4 digit

    num_digits = get_digits(n)


def main():
    input_num = int(input())

if __name__ == "__main__":
    main()
