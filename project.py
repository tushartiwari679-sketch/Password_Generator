import tkinter as tk
from tkinter import messagebox
import random
import string

# ---------------- PASSWORD GENERATOR LOGIC ---------------- #

def generate_password(length, use_upper, use_lower, use_digits, use_symbols):
    if length < 8:
        raise ValueError("Password length should be at least 8 characters.")

    pool = ""

    if use_upper:
        pool += string.ascii_uppercase
    if use_lower:
        pool += string.ascii_lowercase
    if use_digits:
        pool += string.digits
    if use_symbols:
        pool += string.punctuation

    if not pool:
        raise ValueError("Select at least one character type!")

    password = "".join(random.choice(pool) for _ in range(length))
    return password


# ---------------- PASSWORD STRENGTH FUNCTION ---------------- #

def check_strength(password):
    length = len(password)
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)

    score = sum([has_upper, has_lower, has_digit, has_symbol])

    if length >= 12 and score == 4:
        return "Strong", "green"
    elif length >= 8 and score >= 2:
        return "Moderate", "orange"
    else:
        return "Weak", "red"


# ---------------- GUI WINDOW ---------------- #

root = tk.Tk()
root.title("Password Generator")
root.geometry("420x420")
root.config(bg="#FAF5F5")

title = tk.Label(root, text="Password Generator", font=("Arial", 18, "bold"), bg="#f5f5f5")
title.pack(pady=10)

subtitle = tk.Label(root, text="Generate strong unique passwords", font=("Arial", 11), bg="#f5f5f5")
subtitle.pack()

# Password Display Box
password_var = tk.StringVar()
password_entry = tk.Entry(root, textvariable=password_var, font=("Arial", 14), width=28, justify="center")
password_entry.pack(pady=15)

# Strength Label
strength_label = tk.Label(root, text="", font=("Arial", 12, "bold"), bg="#f5f5f5")
strength_label.pack()

# Slider for Length
tk.Label(root, text="Password Length", font=("Arial", 12), bg="#f5f5f5").pack()
length_var = tk.IntVar(value=10)

length_slider = tk.Scale(
    root, from_=8, to=30, orient="horizontal", variable=length_var,
    bg="#f5f5f5", highlightthickness=0
)
length_slider.pack(pady=5)


# Toggle Buttons
def create_toggle(text, var):
    frame = tk.Frame(root, bg="#f5f5f5")
    frame.pack(anchor="w", padx=50)
    label = tk.Label(frame, text=text, font=("Arial", 12), bg="#f5f5f5")
    label.pack(side="left")

    toggle = tk.Checkbutton(frame, variable=var, bg="#f5f5f5")
    toggle.pack(side="right")
    return toggle

use_upper = tk.IntVar(value=1)
use_lower = tk.IntVar(value=1)
use_digits = tk.IntVar(value=1)
use_symbols = tk.IntVar(value=1)

create_toggle("Include Uppercase Letters", use_upper)
create_toggle("Include Lowercase Letters", use_lower)
create_toggle("Include Numbers", use_digits)
create_toggle("Include Symbols", use_symbols)


# ---------------- Generate Function ---------------- #

def update_password():
    try:
        pwd = generate_password(
            length_var.get(),
            use_upper.get(),
            use_lower.get(),
            use_digits.get(),
            use_symbols.get()
        )
        password_var.set(pwd)

        strength, color = check_strength(pwd)
        strength_label.config(text=f"Strength: {strength}", fg=color)

    except Exception as e:
        messagebox.showerror("Error", str(e))


# ---------------- Buttons ---------------- #

btn_frame = tk.Frame(root, bg="#f5f5f5")
btn_frame.pack(pady=15)

generate_btn = tk.Button(btn_frame, text="Generate", font=("Arial", 12), command=update_password)
generate_btn.grid(row=0, column=0, padx=10)

def copy_password():
    root.clipboard_clear()
    root.clipboard_append(password_var.get())
    messagebox.showinfo("Copied", "Password copied to clipboard!")

copy_btn = tk.Button(btn_frame, text="Copy", font=("Arial", 12), command=copy_password)
copy_btn.grid(row=0, column=1, padx=10)

update_password()  # Generate one on startup

root.mainloop()