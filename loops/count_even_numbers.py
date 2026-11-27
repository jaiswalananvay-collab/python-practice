"""Count even numbers from 1 to a chosen limit."""


def main():
    limit = int(input("Enter a positive limit: "))
    count = 0
    number = 1

    while number <= limit:
        if number % 2 == 0:
            count += 1
        number += 1

    print(f"There are {count} even numbers from 1 to {limit}.")


if __name__ == "__main__":
    main()
