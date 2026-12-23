def min_number(text: str) -> int:
    try:
        digits_txt = text.replace(",", "").split(" ")
    except AttributeError:
        return -1

    digits = sorted([int(t) for t in digits_txt])

    # print(digits)

    if all(d == 0 for d in digits):
        return 0

    zero_digits_idx = []

    for i, n in enumerate(digits):
        if n == 0:
            zero_digits_idx.append(i)

    # print(zero_digits_idx)

    i = len(zero_digits_idx) - 1
    while i >= 0:
        digits[i], digits[i + 1] = digits[i + 1], digits[i]
        i -= 1

    digits_cnt = len(digits)

    res = 0
    exp = 1
    for n in range(digits_cnt):
        digits_eval = digits[::-1]
        res += digits_eval[n] * exp
        exp *= 10

    return res

# # Test
# # DO NOT SUBMIT
# txt = input()
# print(min_number(txt))
