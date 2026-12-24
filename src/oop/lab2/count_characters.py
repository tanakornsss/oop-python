def count_chars(words: list[str], char: str) -> list[int]:

    char_cnt = []

    for w in words:
        current = 0
        for c in w:
            if c == char.lower() or c == char.upper():
                current += 1
        char_cnt.append(current)

    return char_cnt

print(count_chars(["", "", ""], "d"))
