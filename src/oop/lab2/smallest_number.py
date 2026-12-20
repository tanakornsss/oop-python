def min_number(text: str) -> int:
    digits_txt = text.split(" ")
    digits = sorted([int(t) for t in digits_txt])

    if digits[0] == 0:
        digits[0], digits[1] = digits[1], digits[0]

    digits_cnt = len(digits)

    res = 0
    exp = 1
    for n in range(digits_cnt):
        digits_eval = digits[::-1]
        res += digits_eval[n] * exp
        exp *= 10

    return res

# Test
# DO NOT SUBMIT
txt = input()
print(min_number(txt))
