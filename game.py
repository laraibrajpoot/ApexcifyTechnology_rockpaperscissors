import tkinter as tk
import random
from tkinter import simpledialog, messagebox

# Game data
options = ["rock", "paper", "scissors"]
user_score = 0
ai_score = 0
user_name = ""
leaderboard = {}

# Emojis
icons = {
    "rock": "✊",
    "paper": "✋",
    "scissors": "✌️"
}

# Play function
def play(choice):
    global user_score, ai_score

    ai_choice = random.choice(options)

    user_label.config(text=f"{user_name}: {icons[choice]} {choice}")
    ai_label.config(text=f"AI: {icons[ai_choice]} {ai_choice}")

    if choice == ai_choice:
        result = "It's a Tie!"
        color = "yellow"

    elif (choice == "rock" and ai_choice == "scissors") or \
         (choice == "paper" and ai_choice == "rock") or \
         (choice == "scissors" and ai_choice == "paper"):

        user_score += 1
        result = f"{user_name} Wins!"
        color = "#00ff9c"

    else:
        ai_score += 1
        result = "AI Wins!"
        color = "#ff4c4c"

    result_label.config(text=result, fg=color)
    score_label.config(text=f"{user_name}: {user_score}   AI: {ai_score}")

    leaderboard[user_name] = user_score


# Start Game
def start_game():
    global user_name, user_score, ai_score

    user_name = simpledialog.askstring("Player Name", "Enter your name:")

    if not user_name:
        user_name = "Player"

    user_score = 0
    ai_score = 0

    score_label.config(text=f"{user_name}: 0   AI: 0")
    result_label.config(text="Game Started!", fg="white")


# Show Leaderboard
def show_leaderboard():

    if not leaderboard:
        messagebox.showinfo("Leaderboard", "No scores yet!")
        return

    board = ""

    for player, score in leaderboard.items():
        board += f"{player} : {score}\n"

    messagebox.showinfo("Leaderboard", board)


# Quit
def quit_game():
    window.destroy()


# Window
window = tk.Tk()
window.title("Rock Paper Scissors AI Game")
window.geometry("750x500")
window.configure(bg="#0f172a")


# Sidebar
sidebar = tk.Frame(window, bg="#111827", width=150)
sidebar.pack(side="left", fill="y")

title = tk.Label(
    sidebar,
    text="MENU",
    bg="#111827",
    fg="white",
    font=("Arial", 16, "bold")
)
title.pack(pady=20)

start_btn = tk.Button(
    sidebar,
    text="Start Game",
    width=12,
    command=start_game,
    bg="#22c55e",
    fg="white"
)
start_btn.pack(pady=10)

leader_btn = tk.Button(
    sidebar,
    text="Leaderboard",
    width=12,
    command=show_leaderboard,
    bg="#3b82f6",
    fg="white"
)
leader_btn.pack(pady=10)

quit_btn = tk.Button(
    sidebar,
    text="Quit",
    width=12,
    command=quit_game,
    bg="#ef4444",
    fg="white"
)
quit_btn.pack(pady=10)


# Main area
main = tk.Frame(window, bg="#0f172a")
main.pack(expand=True, fill="both")

game_title = tk.Label(
    main,
    text="ROCK • PAPER • SCISSORS",
    font=("Arial", 24, "bold"),
    fg="#22d3ee",
    bg="#0f172a"
)
game_title.pack(pady=20)

score_label = tk.Label(
    main,
    text="Press Start Game",
    font=("Arial", 18),
    fg="white",
    bg="#0f172a"
)
score_label.pack(pady=10)

user_label = tk.Label(main, text="", font=("Arial", 14), fg="#22d3ee", bg="#0f172a")
user_label.pack()

ai_label = tk.Label(main, text="", font=("Arial", 14), fg="#f43f5e", bg="#0f172a")
ai_label.pack()

result_label = tk.Label(main, text="", font=("Arial", 16, "bold"), bg="#0f172a")
result_label.pack(pady=15)


# Buttons frame
btn_frame = tk.Frame(main, bg="#0f172a")
btn_frame.pack(pady=20)

rock_btn = tk.Button(
    btn_frame,
    text="✊ Rock",
    font=("Arial", 14),
    width=10,
    bg="#06b6d4",
    command=lambda: play("rock")
)
rock_btn.grid(row=0, column=0, padx=15)

paper_btn = tk.Button(
    btn_frame,
    text="✋ Paper",
    font=("Arial", 14),
    width=10,
    bg="#22c55e",
    command=lambda: play("paper")
)
paper_btn.grid(row=0, column=1, padx=15)

scissors_btn = tk.Button(
    btn_frame,
    text="✌️ Scissors",
    font=("Arial", 14),
    width=10,
    bg="#ef4444",
    command=lambda: play("scissors")
)
scissors_btn.grid(row=0, column=2, padx=15)


window.mainloop()