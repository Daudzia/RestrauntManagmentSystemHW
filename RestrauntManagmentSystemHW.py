import tkinter as tk
import random
def play(user_choice):
    options = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(options)
    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win! 🎉"
    else:
        result = "Computer Wins! 🤖"
    user_label.config(text=f"You chose: {user_choice}")
    comp_label.config(text=f"Computer chose: {computer_choice}")
    result_label.config(text=result)
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x350")
root.config(padx=20, pady=20)
title = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 20, "bold"))
title.pack(pady=10)
user_label = tk.Label(root, text="Make your move!", font=("Arial", 12))
user_label.pack()
comp_label = tk.Label(root, text="", font=("Arial", 12))
comp_label.pack()
result_label = tk.Label(root, text="", font=("Arial", 14, "bold"), fg="blue")
result_label.pack(pady=20)
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)
tk.Button(btn_frame, text="Rock", width=10, command=lambda: play("Rock")).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Paper", width=10, command=lambda: play("Paper")).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Scissors", width=10, command=lambda: play("Scissors")).grid(row=0, column=2, padx=5)

root.mainloop()