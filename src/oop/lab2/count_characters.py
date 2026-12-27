def count_chars(words, chars):
    chars = set(chars.lower()) if isinstance(chars, str) else set()

    return [
        sum(1 for c in word.lower() if c in chars)
        for word in words
    ]
