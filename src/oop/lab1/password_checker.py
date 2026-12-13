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

# Rule 1: Length atleast 8 letter
strlen = len(passwd)
has_enough_len = strlen >= 8

# Rule 2: Have uppercase
upper_cnt = sum(1 for char in passwd if char.isupper())
has_upper = upper_cnt is not None

# Rule 3: Have lower
lower_cnt = sum(1 for char in passwd if char.islower())
has_lower = lower_cnt is not None

# Rule 4: Have digit
digit_cnt = sum(1 for char in passwd if char.isdigit())
has_digit = digit_cnt is not None

# Rule 5: Have special char
special_cnt = sum(1 for char in passwd if not char.isalnum() and not char.isspace())
has_special = special_cnt is not None

# Rule 6: Have no space
has_no_space = any(not char.isspace() for char in passwd)

# Rule 7: Have no repeated characters
has_no_repeat = "ff"

print(f"Upper: {upper_cnt}, Lower: {lower_cnt}, Digit: {digit_cnt}, Special: {special_cnt}")
