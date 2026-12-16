def main():
    plate = input("Plate: ")

    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):

    if len(s) < 2 or len(s) > 6:
        return False

    if not s[0].isalpha() or not s[1].isalpha():
        return False

    number_started = False

    for c in s:

        if c == "0" and not number_started:
            return False

        if c.isdigit():
            number_started = True

        if number_started and c.isalpha():
            return False

        if not c.isalnum():
            return False

    return True

if __name__ == "__main__":
    main()