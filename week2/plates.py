def is_valid(s):
    if len(s) < 2 or len(s) > 6:
        return False

    if not s[0:2].isalpha():
        return False

    number_started = False

    for c in s:
        if not c.isalnum():
            return False

        if c.isdigit():
            if not number_started and c == "0":
                return False
            number_started = True

        elif c.isalpha() and number_started:
            return False

    return True


def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


if __name__ == "__main__":
    main()