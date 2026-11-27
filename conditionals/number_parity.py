"""Report whether a number is even or odd."""


def main():
    number = int(input("Enter a number: "))
    if number % 2 == 0:
        print("Your number is even.")
    else:
        print("Your number is odd.")


if __name__ == "__main__":
    main()
