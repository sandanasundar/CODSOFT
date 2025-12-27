import tkinter as tk
import random

# Game choices
choices = ["rock", "paper", "scissor"]

# Main window
window = tk.Tk()
window.title("Rock Paper Scissor Game")
window.geometry("350x300")
window.configure(bg="#E6E6FA")  # lavender

# Title label
title_label = tk.Label(
    window,
    text="Rock Paper Scissor",
    font=("Arial", 16, "bold"),
    bg="#E6E6FA",
    fg="#2F4F4F"
)
title_label.pack(pady=10)

# Result label
result_label = tk.Label(
    window,
    text="Choose rock, paper, or scissor",
    font=("Arial", 11),
    bg="#E6E6FA",
    fg="#000080"
)
result_label.pack(pady=10)

# Game logic function
def play(player):
    computer = random.choice(choices)

    if player == computer:
        result = f"You chose {player}\nComputer chose {computer}\nIt's a draw!"

    elif player == "rock" and computer == "scissor":
        result = f"You chose {player}\nComputer chose {computer}\nYou win!"

    elif player == "scissor" and computer == "paper":
        result = f"You chose {player}\nComputer chose {computer}\nYou win!"

    elif player == "paper" and computer == "rock":
        result = f"You chose {player}\nComputer chose {computer}\nYou win!"

    else:
        result = f"You chose {player}\nComputer chose {computer}\nComputer wins!"

    result_label.config(text=result)

# Buttons
button_frame = tk.Frame(window, bg="#E6E6FA")
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Rock",
    width=10,
    command=lambda: play("rock")
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame,
    text="Paper",
    width=10,
    command=lambda: play("paper")
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame,
    text="Scissor",
    width=10,
    command=lambda: play("scissor")
).grid(row=0, column=2, padx=5)

# Exit button
tk.Button(
    window,
    text="Exit",
    bg="#FF6F61",
    fg="white",
    width=10,
    command=window.destroy
).pack(pady=15)

window.mainloop()
