"""Classify a person into a broad age group."""


def main():
    age = int(input("Enter your age: "))

    if age < 0:
        print("Age cannot be negative.")
    elif age <= 1:
        print("You are a baby.")
    elif age <= 12:
        print("You are a child.")
    elif age <= 19:
        print("You are a teenager.")
    else:
        print("You are an adult.")


if __name__ == "__main__":
    main()
