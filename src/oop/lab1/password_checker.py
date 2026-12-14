def get_password_details(passwd: str) -> dict:

    strlen = len(passwd)
    upper_cnt = sum(1 for char in passwd if char.isupper())
    lower_cnt = sum(1 for char in passwd if char.islower())
    digit_cnt = sum(1 for char in passwd if char.isdigit())
    special_cnt = sum(1 for char in passwd if not char.isalnum() and not char.isspace())

    return {
        "strlen": strlen,
        "upper_cnt": upper_cnt,
        "lower_cnt": lower_cnt,
        "digit_cnt": digit_cnt,
        "special_cnt": special_cnt
    }

def get_password_strength(passwd_info: dict):
    strlen = passwd_info["strlen"]
    upper_cnt = passwd_info["upper_cnt"]
    lower_cnt = passwd_info["lower_cnt"]
    digit_cnt = passwd_info["digit_cnt"]
    special_cnt = passwd_info["special_cnt"]

    # Rule 1: Length atleast 8 letter
    has_enough_len = strlen >= 8

    # Rule 2: Have uppercase
    has_upper = upper_cnt is not None

    # Rule 3: Have lower
    has_lower = lower_cnt is not None

    # Rule 4: Have digit
    has_digit = digit_cnt is not None

    # Rule 5: Have special char
    has_special = special_cnt is not None

    # Rule 6: Have no space

    # Rule 7: Have no repeated characters
    

passwd = str(input())

MESSAGES = [
    'too short',
    'missing uppercase',
    'missing lowercase',
    'missing digit',
    'missing special character',
    'contains space',
    'has 3 repeated characters',
]
