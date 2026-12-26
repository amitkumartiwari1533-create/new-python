
import tkinter as tk
import random

# Scores
hscore = 0
cscore = 0

# Game function
def play(user):
    global hscore, cscore

    com = random.randint(1, 3)

    choices = {
        1: "🪨 Stone",
        2: "📄 Paper",
        3: "✂️ Scissors"
    }

    user_choice.config(text="You: " + choices[user])
    computer_choice.config(text="Computer: " + choices[com])

    if user == com:
        result.config(text="🤝 It's a Draw!", fg="orange")

    elif (user == 1 and com == 3) or \
         (user == 2 and com == 1) or \
         (user == 3 and com == 2):

        hscore += 1
        result.config(text="🥳 You Won This Round!", fg="green")

    else:
        cscore += 1
        result.config(text="😢 Computer Won This Round!", fg="red")

    score.config(text=f"You: {hscore}     Computer: {cscore}")

    if hscore == 5:
        result.config(text="🏆 YOU WON THE GAME!", fg="green")
        disable_buttons()

    elif cscore == 5:
        result.config(text="💻 COMPUTER WON THE GAME!", fg="red")
        disable_buttons()


# Disable buttons
def disable_buttons():
    stone_btn.config(state="disabled")
    paper_btn.config(state="disabled")
    scissors_btn.config(state="disabled")


# Reset function
def reset():
    global hscore, cscore

    hscore = 0
    cscore = 0

    score.config(text="You: 0     Computer: 0")
    user_choice.config(text="You: ")
    computer_choice.config(text="Computer: ")
    result.config(text="Choose your move!", fg="white")

    stone_btn.config(state="normal")
    paper_btn.config(state="normal")
    scissors_btn.config(state="normal")


# Main window
root = tk.Tk()
root.title("Stone Paper Scissors Game")
root.geometry("500x550")
root.config(bg="#20243a")
root.resizable(False, False)

# Heading
title = tk.Label(
    root,
    text="STONE PAPER SCISSORS",
    font=("Arial", 22, "bold"),
    bg="#20243a",
    fg="white"
)
title.pack(pady=25)

# Score
score = tk.Label(
    root,
    text="You: 0     Computer: 0",
    font=("Arial", 18, "bold"),
    bg="#303654",
    fg="white",
    padx=20,
    pady=15
)
score.pack(pady=15)

# Choices
user_choice = tk.Label(
    root, text="You: ",
    font=("Arial", 16),
    bg="#20243a", fg="white"
)
user_choice.pack(pady=10)

computer_choice = tk.Label(
    root, text="Computer: ",
    font=("Arial", 16),
    bg="#20243a", fg="white"
)
computer_choice.pack(pady=10)

# Result
result = tk.Label(
    root,
    text="Choose your move!",
    font=("Arial", 17, "bold"),
    bg="#20243a",
    fg="white"
)
result.pack(pady=20)

# Buttons
stone_btn = tk.Button(
    root, text="🪨 STONE",
    font=("Arial", 14, "bold"),
    width=15, bg="#5661a8", fg="white",
    command=lambda: play(1)
)
stone_btn.pack(pady=8)

paper_btn = tk.Button(
    root, text="📄 PAPER",
    font=("Arial", 14, "bold"),
    width=15, bg="#5661a8", fg="white",
    command=lambda: play(2)
)
paper_btn.pack(pady=8)

scissors_btn = tk.Button(
    root, text="✂️ SCISSORS",
    font=("Arial", 14, "bold"),
    width=15, bg="#5661a8", fg="white",
    command=lambda: play(3)
)
scissors_btn.pack(pady=8)

# Reset button
reset_btn = tk.Button(
    root,
    text="🔄 RESET GAME",
    font=("Arial", 13, "bold"),
    width=18,
    bg="#e67e22",
    fg="white",
    command=reset
)
reset_btn.pack(pady=25)

# Run application
root.mainloop()
