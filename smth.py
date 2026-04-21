import tkinter as tk
import random

# ── Data ──────────────────────────────────────────────────────────────────────

WORD_BANK = [
    "python", "hangman", "computer", "science", "keyboard",
    "program", "function", "variable", "algorithm", "iteration"
]

MAX_WRONG = 6

# ── Core procedure (AP requirement) ───────────────────────────────────────────

def checkGuess(letter, word, guessed_letters):
    """
    Checks whether a guessed letter is in the word.
    Parameters:
        letter          - the single letter the player guessed
        word            - the secret word string
        guessed_letters - list of letters already guessed
    Returns True if letter is in word, False otherwise.
    """
    found = False                          # sequencing starts here
    for c in word:                         # iteration: loop every character
        if c == letter:                    # selection: does it match?
            found = True
    if letter not in guessed_letters:      # avoid duplicates
        guessed_letters.append(letter)
    return found

# ── Hangman drawing (canvas) ──────────────────────────────────────────────────

def draw_hangman(canvas, wrong_count):
    """Draws hangman body parts on the canvas based on wrong_count (0-6)."""
    canvas.delete("all")

    # Gallows (always visible)
    canvas.create_line(20, 180, 120, 180, width=3)   # base
    canvas.create_line(70, 180, 70, 20,  width=3)    # pole
    canvas.create_line(70, 20,  130, 20, width=3)    # top beam
    canvas.create_line(130, 20, 130, 45, width=3)    # rope

    # Body parts revealed one per wrong guess
    parts = [
        lambda: canvas.create_oval(115, 45, 145, 75, width=2),          # head
        lambda: canvas.create_line(130, 75, 130, 120, width=2),          # body
        lambda: canvas.create_line(130, 85, 110, 105, width=2),          # left arm
        lambda: canvas.create_line(130, 85, 150, 105, width=2),          # right arm
        lambda: canvas.create_line(130, 120, 110, 150, width=2),         # left leg
        lambda: canvas.create_line(130, 120, 150, 150, width=2),         # right leg
    ]

    for i in range(wrong_count):
        parts[i]()

# ── Main game class ───────────────────────────────────────────────────────────

class HangmanGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Hangman")
        self.start_game()
        self.build_ui()

    def start_game(self):
        """Pick a new word and reset game state."""
        self.word = random.choice(WORD_BANK)
        self.guessed_letters = []          # list requirement: stores guesses
        self.wrong_count = 0

    def build_ui(self):
        """Build all tkinter widgets."""

        # Hangman canvas
        self.canvas = tk.Canvas(self.root, width=200, height=200, bg="white")
        self.canvas.grid(row=0, column=0, padx=10, pady=10)
        draw_hangman(self.canvas, self.wrong_count)

        # Word display (blanks)
        self.word_label = tk.Label(self.root, text=self.get_display_word(),
                                   font=("Courier", 24), letter_spacing=8)
        self.word_label.grid(row=1, column=0, pady=10)

        # Wrong guesses label
        self.wrong_label = tk.Label(self.root, text="Wrong guesses: ",
                                    font=("Arial", 12))
        self.wrong_label.grid(row=2, column=0)

        # Input area
        input_frame = tk.Frame(self.root)
        input_frame.grid(row=3, column=0, pady=10)

        self.entry = tk.Entry(input_frame, width=5, font=("Arial", 18))
        self.entry.pack(side="left", padx=5)
        self.entry.bind("<Return>", lambda e: self.handle_guess())

        tk.Button(input_frame, text="Guess", command=self.handle_guess,
                  font=("Arial", 12)).pack(side="left")

        # Message label (win/lose)
        self.message_label = tk.Label(self.root, text="", font=("Arial", 14))
        self.message_label.grid(row=4, column=0)

        # Play again button (hidden until game ends)
        self.again_btn = tk.Button(self.root, text="Play Again",
                                   command=self.reset_game, font=("Arial", 12))

    def get_display_word(self):
        """Returns the word with unguessed letters as underscores."""
        return "  ".join(
            c if c in self.guessed_letters else "_"
            for c in self.word
        )

    def handle_guess(self):
        """Called when the player submits a guess."""
        letter = self.entry.get().lower().strip()
        self.entry.delete(0, tk.END)

        # Validate input
        if len(letter) != 1 or not letter.isalpha():
            self.message_label.config(text="Enter one letter!")
            return
        if letter in self.guessed_letters:
            self.message_label.config(text="Already guessed that!")
            return

        # Call the student-developed procedure
        correct = checkGuess(letter, self.word, self.guessed_letters)

        if not correct:
            self.wrong_count += 1

        # Update all displays
        self.word_label.config(text=self.get_display_word())
        self.wrong_label.config(
            text=f"Wrong guesses: {[l for l in self.guessed_letters if l not in self.word]}"
        )
        draw_hangman(self.canvas, self.wrong_count)

        # Check win / lose
        if all(c in self.guessed_letters for c in self.word):
            self.message_label.config(text="You win!")
            self.end_game()
        elif self.wrong_count >= MAX_WRONG:
            self.message_label.config(text=f"You lose! Word was: {self.word}")
            self.end_game()

    def end_game(self):
        """Disable input and show play again button."""
        self.entry.config(state="disabled")
        self.again_btn.grid(row=5, column=0, pady=5)

    def reset_game(self):
        """Reset everything for a new round."""
        self.again_btn.grid_remove()
        self.start_game()
        self.word_label.config(text=self.get_display_word())
        self.wrong_label.config(text="Wrong guesses: ")
        self.message_label.config(text="")
        self.entry.config(state="normal")
        draw_hangman(self.canvas, self.wrong_count)

# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    root = tk.Tk()
    game = HangmanGame(root)
    root.mainloop()
