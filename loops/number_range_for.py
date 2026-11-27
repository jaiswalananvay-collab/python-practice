"""Print numbers from 1 to a user-provided limit with a for loop."""


def main():
    limit = int(input("Enter a positive limit: "))

    for number in range(1, limit + 1):
        print(number)


if __name__ == "__main__":
    main()
