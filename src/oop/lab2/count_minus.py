def count_minus(text):
    if isinstance(text, str):
        inputs = text.split()
    elif isinstance(text, list):
        inputs = text
    else:
        return -1

    return sum([
        1 for n in inputs
        if isinstance(n, str)
        and len(n) > 1
        and n[0] == '-'
        and all('0' <= c <= '9' for c in n[1:])
        and int(n) < 0
    ])
