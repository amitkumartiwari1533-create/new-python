
import random
import tkinter as tk
from tkinter import messagebox

# Game variables
num = random.randint(1, 100)
tries = 0

# Check guess function
def check_guess():
    global tries

    try:
        guessed = int(entry.get())

        if guessed < 1 or guessed > 100:
            messagebox.showwarning("Invalid Input", "Enter a number between 1 and 100!")
            return

        tries += 1
        tries_label.config(text=f"Attempts: {tries}")

        if guessed == num:
            result_label.config(
                text=f"🎉 Congratulations!\nYou found it in {tries} tries!",
                fg="#22c55e"
            )
            guess_button.config(state="disabled")

        elif guessed > num:
            result_label.config(text="📉 Too High! Go Lower.", fg="#f87171")

        else:
            result_label.config(text="📈 Too Low! Go Higher.", fg="#38bdf8")

        entry.delete(0, tk.END)

    except ValueError:
        messagebox.showwarning("Invalid Input", "Please enter a valid number!")


# Restart game
def restart_game():
    global num, tries

    num = random.randint(1, 100)
    tries = 0

    tries_label.config(text="Attempts: 0")
    result_label.config(text="Start Guessing!", fg="white")
    guess_button.config(state="normal")
    entry.delete(0, tk.END)


# Main Window
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("450x500")
root.configure(bg="#0f172a")
root.resizable(False, False)

# Heading
title = tk.Label(
    root,
    text="🎮 NUMBER GUESSING",
    font=("Arial", 23, "bold"),
    bg="#0f172a",
    fg="#38bdf8"
)
title.pack(pady=25)

# Subtitle
subtitle = tk.Label(
    root,
    text="Guess a number between 1 and 100",
    font=("Arial", 12),
    bg="#0f172a",
    fg="white"
)
subtitle.pack(pady=10)

# Input Box
entry = tk.Entry(
    root,
    font=("Arial", 20),
    justify="center",
    width=12,
    bg="#1e293b",
    fg="white",
    insertbackground="white",
    relief="flat"
)
entry.pack(pady=20)
entry.focus()

# Guess Button
guess_button = tk.Button(
    root,
    text="GUESS",
    font=("Arial", 14, "bold"),
    bg="#2563eb",
    fg="white",
    activebackground="#1d4ed8",
    width=15,
    relief="flat",
    command=check_guess
)
guess_button.pack(pady=10)

# Result
result_label = tk.Label(
    root,
    text="Start Guessing!",
    font=("Arial", 16, "bold"),
    bg="#0f172a",
    fg="white"
)
result_label.pack(pady=25)

# Attempts Counter
tries_label = tk.Label(
    root,
    text="Attempts: 0",
    font=("Arial", 13),
    bg="#0f172a",
    fg="#facc15"
)
tries_label.pack(pady=10)

# Restart Button
restart_button = tk.Button(
    root,
    text="↻ RESTART GAME",
    font=("Arial", 12, "bold"),
    bg="#334155",
    fg="white",
    width=18,
    relief="flat",
    command=restart_game
)
restart_button.pack(pady=20)

# Enter key support
root.bind("<Return>", lambda event: check_guess())

# Run application
root.mainloop()
