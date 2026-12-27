def only_english(text=None):
    letter = []

    if text == None:
        return "None input"

    if isinstance(text, list):
        return [only_english(item) for item in text]

    for i in text:
        try:
            if (ord("A") <= ord(i) <= ord("Z") or (ord("a") <= ord(i) <= ord("z"))):
                letter.append(i)
        except ValueError:
            continue
    
    return "".join(letter)