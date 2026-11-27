"""Perform basic arithmetic on two user-provided numbers."""


def main():
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))

    print(f"Sum: {first_number + second_number}")
    print(f"Difference: {first_number - second_number}")
    print(f"Product: {first_number * second_number}")
    if second_number == 0:
        print("Quotient: undefined (division by zero)")
    else:
        print(f"Quotient: {first_number / second_number}")


if __name__ == "__main__":
    main()
