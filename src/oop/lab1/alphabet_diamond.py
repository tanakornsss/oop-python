def main():
    char = input()

    if len(char) != 1 or not char.isalpha() or not char.isascii():
        print("Invalid")
        return

    n = ord(char.upper()) - ord("A") + 1
    for i in range(-(n - 1), n):
        k = n - 1 - abs(i)
        c = chr(ord("A") + k)
        if k == 0:
            print(" " * abs(i) + c)
        else:
            print(" " * abs(i) + c + " " * (2 * k - 1) + c)

if __name__ == "__main__":
    main()
