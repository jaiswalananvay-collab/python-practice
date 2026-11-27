"""Check whether an age is in the adult working-age range."""


def main():
    age = int(input("Enter your age: "))

    if 18 <= age <= 60:
        print("You are an adult in the selected age range.")
    else:
        print("You are outside the selected age range.")


if __name__ == "__main__":
    main()
