"""Count multiples of three from 1 to a chosen limit."""


def main():
    limit = int(input("Enter a positive limit: "))
    count = 0

    for number in range(1, limit + 1):
        if number % 3 == 0:
            count += 1

    print(f"There are {count} multiples of 3 from 1 to {limit}.")


if __name__ == "__main__":
    main()
