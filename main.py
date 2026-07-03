import tkinter as tk
import random

choices = ["Rock", "Paper", "Scissors"]

user_score = 0
computer_score = 0


def play(user_choice):
    global user_score, computer_score

    computer_choice = random.choice(choices)

    user_choice_label.config(text=f"You Chose: {user_choice}")
    computer_choice_label.config(
        text=f"Computer Chose: {computer_choice}"
    )

    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (
        (user_choice == "Rock" and computer_choice == "Scissors")
        or
        (user_choice == "Paper" and computer_choice == "Rock")
        or
        (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        result = "You Win!"
        user_score += 1
    else:
        result = "Computer Wins!"
        computer_score += 1

    result_label.config(text=result)

    score_label.config(
        text=f"Your Score: {user_score} | Computer Score: {computer_score}"
    )


def reset_game():
    global user_score, computer_score

    user_score = 0
    computer_score = 0

    user_choice_label.config(text="You Chose: ")
    computer_choice_label.config(text="Computer Chose: ")
    result_label.config(text="")

    score_label.config(
        text="Your Score: 0 | Computer Score: 0"
    )


# Main Window
root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("600x500")
root.resizable(False, False)

title = tk.Label(
    root,
    text="ROCK PAPER SCISSORS",
    font=("Arial", 22, "bold")
)
title.pack(pady=20)

instruction = tk.Label(
    root,
    text="Choose Rock, Paper, or Scissors",
    font=("Arial", 12)
)
instruction.pack()

# Buttons Frame
button_frame = tk.Frame(root)
button_frame.pack(pady=20)

rock_btn = tk.Button(
    button_frame,
    text="🪨 Rock",
    width=12,
    font=("Arial", 12),
    command=lambda: play("Rock")
)
rock_btn.grid(row=0, column=0, padx=10)

paper_btn = tk.Button(
    button_frame,
    text="📄 Paper",
    width=12,
    font=("Arial", 12),
    command=lambda: play("Paper")
)
paper_btn.grid(row=0, column=1, padx=10)

scissors_btn = tk.Button(
    button_frame,
    text="✂️ Scissors",
    width=12,
    font=("Arial", 12),
    command=lambda: play("Scissors")
)
scissors_btn.grid(row=0, column=2, padx=10)

# Choice Display
user_choice_label = tk.Label(
    root,
    text="You Chose:",
    font=("Arial", 14)
)
user_choice_label.pack(pady=10)

computer_choice_label = tk.Label(
    root,
    text="Computer Chose:",
    font=("Arial", 14)
)
computer_choice_label.pack(pady=10)

# Result
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 18, "bold")
)
result_label.pack(pady=20)

# Score
score_label = tk.Label(
    root,
    text="Your Score: 0 | Computer Score: 0",
    font=("Arial", 14)
)
score_label.pack(pady=10)

# Reset Button
reset_btn = tk.Button(
    root,
    text="Reset Game",
    width=15,
    bg="red",
    fg="white",
    font=("Arial", 12),
    command=reset_game
)
reset_btn.pack(pady=20)

root.mainloop()