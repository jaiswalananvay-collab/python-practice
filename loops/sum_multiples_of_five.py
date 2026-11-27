"""Print and sum multiples of five up to a chosen limit."""


def main():
    limit = int(input("Enter a positive limit: "))
    total = 0

    for number in range(1, limit + 1):
        if number % 5 == 0:
            print(number)
            total += number

    print(f"The sum of numbers divisible by 5 is {total}.")


if __name__ == "__main__":
    main()
