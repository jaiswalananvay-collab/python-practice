"""Print numbers divisible by 2 or 3 up to a chosen limit."""


def main():
    limit = int(input("Enter a positive limit: "))

    for number in range(1, limit + 1):
        if number % 2 == 0 or number % 3 == 0:
            print(number)


if __name__ == "__main__":
    main()
