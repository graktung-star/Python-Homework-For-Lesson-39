import tkinter as tk
from datetime import date
from tkinter import messagebox

def calculate_age():
    try:
        day = int(entry_day.get())
        month = int(entry_month.get())
        year = int(entry_year.get())

        birth_date = date(year, month, day)
        today = date.today()

        age = today.year - birth_date.year
        if (today.month, today.day) < (birth_date.month, birth_date.day):
            age -= 1

        result_label.config(text=f"Your age is: {age} years")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numeric values for date, month, and year.")

root = tk.Tk()
root.title("Age Calculator")
root.geometry("300x250")

tk.Label(root, text="Date of Birth", font=("Arial", 12, "bold")).pack(pady=10)

tk.Label(root, text="Day").pack()
entry_day = tk.Entry(root)
entry_day.pack()

tk.Label(root, text="Month").pack()
entry_month = tk.Entry(root)
entry_month.pack()

tk.Label(root, text="Year").pack()
entry_year = tk.Entry(root)
entry_year.pack()

tk.Button(root, text="Calculate Age", command=calculate_age).pack(pady=15)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack()

root.mainloop()