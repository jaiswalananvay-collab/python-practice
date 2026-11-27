"""Classify a person into a more detailed age group."""


def main():
    age = int(input("Enter your age: "))

    if age < 0:
        print("Invalid age")
    elif age <= 12:
        print("You are a child.")
    elif age <= 19:
        print("You are a teenager.")
    elif age <= 64:
        print("You are an adult.")
    else:
        print("You are a senior.")


if __name__ == "__main__":
    main()
