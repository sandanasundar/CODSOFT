import tkinter as tk
from tkinter import messagebox

def calculate():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        op = selected_op.get()

        if op == "+":
            res = num1 + num2
        elif op == "-":
            res = num1 - num2
        elif op == "*":
            res = num1 * num2
        elif op == "/":
            if num2 == 0:
                messagebox.showerror("Error", "Division by zero not allowed")
                return
            res = num1 / num2
        else:
            messagebox.showerror("Error", "Select an operation")
            return

        result_label.config(text=f"Result\n{res}")

        for btn in op_buttons:
            btn.config(bg="white")

        selected_op.set("")

    except ValueError:
        messagebox.showerror("Error", "Enter valid numbers")


root = tk.Tk()
root.title("Minimal Calculator")
root.geometry("320x380")
root.configure(bg="white")
root.resizable(False, False)

selected_op = tk.StringVar()
op_buttons = []

tk.Label(
    root,
    text="Calculator",
    font=("Segoe UI", 18, "bold"),
    bg="white",
    fg="#1f4fd8"
).pack(pady=15)

entry_style = {
    "font": ("Segoe UI", 12),
    "bg": "#e6e6fa",
    "bd": 0,
    "justify": "center"
}

entry1 = tk.Entry(root, **entry_style)
entry1.pack(pady=8, ipadx=10, ipady=6)

entry2 = tk.Entry(root, **entry_style)
entry2.pack(pady=8, ipadx=10, ipady=6)

btn_frame = tk.Frame(root, bg="white")
btn_frame.pack(pady=15)

def op_button(text):
    btn = tk.Button(
        btn_frame,
        text=text,
        width=4,
        font=("Segoe UI", 12),
        bg="white",
        fg="#1f4fd8",
        bd=1,
        relief="solid",
        command=lambda t=text, b=None: select_op(t, b)
    )
    op_buttons.append(btn)
    return btn

def select_op(op, button):
    selected_op.set(op)
    for btn in op_buttons:
        btn.config(bg="white")
    button.config(bg="#e6e6fa")

op_button("+").grid(row=0, column=0, padx=6)
op_button("-").grid(row=0, column=1, padx=6)
op_button("*").grid(row=0, column=2, padx=6)
op_button("/").grid(row=0, column=3, padx=6)

for btn in op_buttons:
    btn.config(command=lambda b=btn, t=btn["text"]: select_op(t, b))

tk.Button(
    root,
    text="Calculate",
    font=("Segoe UI", 12, "bold"),
    bg="#2ecc71",
    fg="white",
    bd=0,
    command=calculate
).pack(pady=18, ipadx=20, ipady=8)

result_box = tk.Frame(root, bg="white", bd=1, relief="solid")
result_box.pack(pady=10, ipadx=20, ipady=10)

result_label = tk.Label(
    result_box,
    text="Result",
    font=("Segoe UI", 12),
    bg="white",
    fg="#1f4fd8",
    justify="center"
)
result_label.pack()

root.mainloop()
