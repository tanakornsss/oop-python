def is_int(n: str) -> bool:
    try:
        int(n)
        return True
    except (TypeError, ValueError):
        return False

def count_minus(text: str) -> int:
    inputs = text.split(" ")

    return sum(
        1 for input in inputs
        if is_int(input) and int(input) < 0
    )

print(count_minus("-3 abc -4.5 -7"))
