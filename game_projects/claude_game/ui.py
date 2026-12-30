"""Desktop window for the number guessing game."""
import random
import tkinter as tk

from game import check_guess

BG, INK, MUTED = "#14324a", "#f5f9fc", "#9db8cc"
TRACK, LIVE, ACTION = "#274c69", "#ffcf4a", "#ffffff"
FONT = "Avenir Next"


class GuessApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        root.title("Number guess")
        root.configure(bg=BG, padx=40, pady=30)
        root.resizable(False, False)

        self.message = self._label(24, INK)
        self.detail = self._label(13, MUTED)

        # Number line: the lit part is where the secret can still be.
        self.line = tk.Canvas(root, width=440, height=60, bg=BG, highlightthickness=0)
        self.line.pack(pady=18)

        self.entry = tk.Entry(root, width=4, justify="center", font=(FONT, 36),
                              bg=INK, fg=BG, insertbackground=BG, relief="flat")
        self.entry.pack()
        root.bind("<Return>", lambda _: self.submit())

        # A Label styled as a button: macOS ignores colours on tk.Button.
        self.button = tk.Label(root, font=(FONT, 15, "bold"), bg=ACTION, fg=BG,
                               padx=28, pady=8, cursor="hand2")
        self.button.pack(pady=(16, 0))
        self.button.bind("<Button-1>", lambda _: self.submit())

        self.new_game()

    def _label(self, size: int, colour: str) -> tk.Label:
        label = tk.Label(self.root, font=(FONT, size), bg=BG, fg=colour)
        label.pack()
        return label

    def new_game(self) -> None:
        self.secret = random.randint(1, 100)
        self.low, self.high = 1, 100
        self.attempts = 0
        self.over = False
        self.message.config(text="Guess my number")
        self.detail.config(text="Type a number and press Return")
        self.button.config(text="Guess")
        self.entry.config(state="normal")
        self.entry.delete(0, "end")
        self.entry.focus_set()
        self.draw_line()

    def draw_line(self) -> None:
        def x(n: int) -> float:
            return 20 + (n - 1) * 400 / 99

        self.line.delete("all")
        self.line.create_line(x(1), 22, x(100), 22, width=10, fill=TRACK, capstyle="round")
        self.line.create_line(x(self.low), 22, x(self.high), 22, width=10,
                              fill=LIVE, capstyle="round")
        for n in {self.low, self.high}:
            self.line.create_text(x(n), 45, text=str(n), fill=INK, font=(FONT, 12))

    def submit(self) -> None:
        if self.over:
            self.new_game()
            return
        try:
            guess = int(self.entry.get())
        except ValueError:
            guess = None
        if guess is None or not 1 <= guess <= 100:
            self.detail.config(text="Enter a whole number from 1 to 100")
            return

        self.attempts += 1
        result = check_guess(guess, self.secret)
        tries = f"{self.attempts} {'guess' if self.attempts == 1 else 'guesses'}"
        if result == "correct":
            self.over = True
            self.low = self.high = guess
            self.message.config(text=f"{guess} is correct")
            self.detail.config(text=f"You got it in {tries}")
            self.button.config(text="Play again")
            self.entry.config(state="disabled")
        else:
            if result == "low":
                self.low = max(self.low, guess + 1)
            else:
                self.high = min(self.high, guess - 1)
            self.message.config(text=f"{guess} is too {result}")
            self.detail.config(text=f"{tries} so far")
            self.entry.delete(0, "end")
        self.draw_line()

def main() -> None:
    root = tk.Tk()
    GuessApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()