"""Return whether a number is even or odd."""


def is_even(number):
    return number % 2 == 0


number = 17
print(f"{number} is {'even' if is_even(number) else 'odd'}.")
