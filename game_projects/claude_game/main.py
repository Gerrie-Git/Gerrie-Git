"""Command-line entry point."""
import random

from game import check_guess


def main() -> None:
    secret = random.randint(1, 100)
    attempts = 0
    print("Guess a number between 1 and 100.")
    while True:
        try:
            guess = int(input("> "))
        except ValueError:
            print("Please enter a whole number.")
            continue
        attempts += 1
        result = check_guess(guess, secret)
        if result == "correct":
            print(f"Correct! Attempts: {attempts}")
            return
        print(f"Too {result}.")


if __name__ == "__main__":
    main()
