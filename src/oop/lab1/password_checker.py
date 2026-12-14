def get_password_details(passwd: str) -> dict:

    strlen = len(passwd)
    upper_cnt = sum(1 for char in passwd if char.isupper())
    lower_cnt = sum(1 for char in passwd if char.islower())
    digit_cnt = sum(1 for char in passwd if char.isdigit())
    special_cnt = sum(1 for char in passwd if not char.isalnum() and not char.isspace())

    has_space = any(char.isspace() for char in passwd)
    has_repeated = any(a == b == c for a, b, c in zip(passwd, passwd[1:], passwd[2:]))

    return {
        "strlen": strlen,
        "upper_cnt": upper_cnt,
        "lower_cnt": lower_cnt,
        "digit_cnt": digit_cnt,
        "special_cnt": special_cnt,
        "has_space": has_space,
        "has_repeated": has_repeated
    }

def get_password_errors(passwd_info: dict) -> list[str]:

    MESSAGES = [
        'too short',
        'missing uppercase',
        'missing lowercase',
        'missing digit',
        'missing special character',
        'contains space',
        'has 3 repeated characters',
    ]

    errors = []

    strlen = passwd_info["strlen"]
    upper_cnt = passwd_info["upper_cnt"]
    lower_cnt = passwd_info["lower_cnt"]
    digit_cnt = passwd_info["digit_cnt"]
    special_cnt = passwd_info["special_cnt"]

    # Rule 1: Length atleast 8 letter
    has_enough_len = strlen >= 8

    # Rule 2: Have uppercase
    has_upper = upper_cnt > 0

    # Rule 3: Have lower
    has_lower = lower_cnt > 0

    # Rule 4: Have digit
    has_digit = digit_cnt > 0

    # Rule 5: Have special char
    has_special = special_cnt > 0

    # Rule 6: Have no space
    has_no_space = not passwd_info["has_space"]

    # Rule 7: Have no repeated characters
    has_no_repeated = not passwd_info["has_repeated"]

    if not has_enough_len:
        errors.append(MESSAGES[0])
    if not has_upper:
        errors.append(MESSAGES[1])
    if not has_lower:
        errors.append(MESSAGES[2])
    if not has_digit:
        errors.append(MESSAGES[3])
    if not has_special:
        errors.append(MESSAGES[4])
    if not has_no_space:
        errors.append(MESSAGES[5])
    if not has_no_repeated:
        errors.append(MESSAGES[6])

    return errors

def main():
    passwd = str(input())
    passwd_details = get_password_details(passwd)

    upper_cnt = passwd_details["upper_cnt"]
    lower_cnt = passwd_details["lower_cnt"]
    digit_cnt = passwd_details["digit_cnt"]
    special_cnt = passwd_details["special_cnt"]

    error_list = get_password_errors(passwd_details)
    error_size = len(error_list)

    print(f"Upper: {upper_cnt}, Lower: {lower_cnt}, Digit: {digit_cnt}, Special: {special_cnt}")

    print("Strength: ", end="")
    if error_size <= 0:
        print("Strong")
    elif 1 <= error_size <= 2:
        print("Medium")
    else:
        print("Weak")

    for error in error_list:
        print(f"- {error}")

if __name__ == "__main__":
    main()
