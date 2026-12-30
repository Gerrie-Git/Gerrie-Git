"""Game rules, kept separate from input/output so they can be tested."""


def check_guess(guess: int, secret: int) -> str:
    """Return 'low', 'high' or 'correct'."""
    if guess < secret:
        return "low"
    if guess > secret:
        return "high"
    return "correct"
