"""Classify a mark on a simple grading scale."""


def main():
    mark = int(input("Enter your mark (0-100): "))

    if not 0 <= mark <= 100:
        print("Please enter a mark from 0 to 100.")
    elif mark <= 40:
        print("Fail")
    elif mark <= 59:
        print("Good")
    elif mark <= 75:
        print("Very good")
    elif mark <= 90:
        print("Excellent")
    else:
        print("Outstanding")


if __name__ == "__main__":
    main()
