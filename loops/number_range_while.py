"""Print numbers from 1 to a user-provided limit with a while loop."""


def main():
    limit = int(input("Enter a positive limit: "))
    number = 1

    while number <= limit:
        print(number)
        number += 1


if __name__ == "__main__":
    main()
