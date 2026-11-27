"""Label each number from 1 to a limit as even or odd."""


def main():
    limit = int(input("Enter a positive limit: "))

    for number in range(1, limit + 1):
        label = "even" if number % 2 == 0 else "odd"
        print(f"{number} is {label}")


if __name__ == "__main__":
    main()
