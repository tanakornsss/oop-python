def is_lucky(a: int, b: int) -> bool:

    start = end = 0

    if a > b:
        start = b
        end = a
    else:
        start = a
        end = b

    return False

def main():
    print("Test")

if __name__ == "__main__":
    main()
