import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import re
import random
import string

def check_password():

    password = password_entry.get()

    if password == "":
        messagebox.showwarning(
            "Warning",
            "Please enter a password."

        )
        return

    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Password should be at least 8 characters long.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add at least one uppercase letter.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add at least one lowercase letter.")

    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Add at least one number.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        suggestions.append("Add at least one special character.")
    percentage = (score / 5) * 100


    if score == 5:
      result = "Very Strong Password"
      color = "green"

    elif score == 4:
      result = "Strong Password"
      color = "darkgreen"

    elif score == 3:
      result = "Medium Password"
      color = "orange"

    elif score == 2:
      result = "Weak Password"
      color = "red"

    else:
       result = "Very Weak Password"
       color = "darkred"

    result_label.config(text=result, fg=color)
    score_label.config(text=f"Score: {score}/5")
    percentage_label.config(text=f"Password Strength: {percentage:.0f}%")
    progress["value"] = percentage
     
    if len(suggestions) == 0:
     suggestion_text = "Excellent! Your password is strong."
    else:
     suggestion_text = "\n".join("• " + s for s in suggestions)

    suggestion_label.config(text=suggestion_text)
window = tk.Tk()
window.title("Password Strength Checker")
window.geometry("550x720")
window.resizable(False, False)

heading = tk.Label(
    window,
    text="Password Strength Checker",
    font=("Arial", 18, "bold")
)

heading.pack(pady=20)

password_label = tk.Label(
    window,
    text="Enter Password:",
    font=("Arial", 12)
)

password_label.pack()

password_entry = tk.Entry(
    window,
    width=30,
    show="*",
    font=("Arial", 12)
)

password_entry.pack(pady=10)
def toggle_password():
    if password_entry.cget("show") == "*":
        password_entry.config(show="")
    else:
        password_entry.config(show="*")
def reset_fields():

    password_entry.delete(0, tk.END)

    result_label.config(text="")
    score_label.config(text="")
    percentage_label.config(text="")
    suggestion_label.config(text="")

    progress["value"] = 0

    password_entry.config(show="*")
def generate_password():

    characters = (
        string.ascii_letters +
        string.digits +
        "!@#$%^&*"
    )
    password = "".join(random.choice(characters) for i in range(12))

    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)
def copy_password():

    password = password_entry.get()

    if password == "":
        messagebox.showwarning(
            "Warning",
            "No password to copy."
        )
        return

    window.clipboard_clear()
    window.clipboard_append(password)

    messagebox.showinfo(
        "Copied",
        "Password copied successfully!"
    )   
show_password = tk.Checkbutton(
    window,
    text="Show Password",
    command=toggle_password,
    font=("Arial", 10)
)

show_password.pack()


check_button = tk.Button(
   
    window,
    text="Check Password",
    command=check_password,
    font=("Arial",12,"bold"),
    bg="lightblue",
    padx=10,
    pady=5

)
check_button.pack(pady=15)
reset_button = tk.Button(
    window,
    text="Reset",
    command=reset_fields,
    font=("Arial", 11, "bold"),
    bg="lightcoral",
    padx=10,
    pady=5
)

reset_button.pack(pady=5)
result_label = tk.Label(
    window,
    text="",
    font=("Arial", 14, "bold"),
    fg="blue"
)
generate_button = tk.Button(
    window,
    text="Generate Strong Password",
    command=generate_password,
    font=("Arial", 11, "bold"),
    bg="lightgreen",
    padx=10,
    pady=5
)

generate_button.pack(pady=5)
copy_button = tk.Button(
    window,
    text="Copy Password",
    command=copy_password,
    font=("Arial",11,"bold"),
    bg="gold",
    padx=10,
    pady=5
)

copy_button.pack(pady=5)
result_label.pack(pady=10)


score_label = tk.Label(
    window,
    text="",
    font=("Arial", 12)
)

score_label.pack()

percentage_label = tk.Label(
    window,
    text="",
    font=("Arial", 12)
)

percentage_label.pack()
progress = ttk.Progressbar(
    window,
    orient="horizontal",
    length=300,
    mode="determinate"
)

progress.pack(pady=10)

suggestion_heading = tk.Label(
    window,
    text="Suggestions:",
    font=("Arial", 12, "bold")
)

suggestion_heading.pack(pady=(10, 0))

suggestion_label = tk.Label(
    window,
    text="",
    font=("Arial", 11),
    justify="left",
    wraplength=400
)

suggestion_label.pack(pady=5)

window.mainloop()