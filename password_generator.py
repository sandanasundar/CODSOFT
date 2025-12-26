import tkinter as tk
import random
import string

def generate_password():
    length = int(length_entry.get())
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""

    for i in range(length):
        password += random.choice(characters)

    result_label.config(text="Generated Password:\n" + password)

window = tk.Tk()
window.title("Password Generator")
window.geometry("350x250")
window.configure(bg="#E6E6FA")  # lavender background

tk.Label(
    window,
    text="Password Generator",
    font=("Arial", 16),
    bg="#E6E6FA",
    fg="#2F4F4F"
).pack(pady=10)

tk.Label(
    window,
    text="Enter Password Length:",
    bg="#E6E6FA",
    fg="#000080"
).pack()

length_entry = tk.Entry(
    window,
    bg="white",
    fg="black"
)
length_entry.pack(pady=5)

tk.Button(
    window,
    text="Generate Password",
    command=generate_password,
    bg="#87CEFA",
    fg="black"
).pack(pady=15)

result_label = tk.Label(
    window,
    text="",
    font=("Arial", 12),
    bg="#E6E6FA",
    fg="#4B0082",
    wraplength=300
)
result_label.pack(pady=10)

window.mainloop()
