"""Sum the integers from 1 to a user-provided limit."""


def main():
    limit = int(input("Enter a positive limit: "))
    total = 0

    for number in range(1, limit + 1):
        total += number

    print(f"The sum from 1 to {limit} is {total}.")


if __name__ == "__main__":
    main()
