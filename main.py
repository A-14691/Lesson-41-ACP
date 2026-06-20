import tkinter as tk
from tkinter import ttk


def calculate_interest():
    try:
        principal = float(principal_var.get())
        rate = float(rate_var.get())
        time = float(time_var.get())
    except ValueError:
        result_simple_var.set("Please enter valid numbers.")
        result_compound_var.set("")
        return

    if principal < 0 or rate < 0 or time < 0:
        result_simple_var.set("Values must be non-negative.")
        result_compound_var.set("")
        return

    simple_interest = (principal * rate * time) / 100
    amount_simple = principal + simple_interest
    compound_amount = principal * ((1 + rate / 100) ** time)
    compound_interest = compound_amount - principal

    result_simple_var.set(
        f"Simple Interest: {simple_interest:.2f}  |  Total Amount: {amount_simple:.2f}"
    )
    result_compound_var.set(
        f"Compound Interest: {compound_interest:.2f}  |  Total Amount: {compound_amount:.2f}"
    )


root = tk.Tk()
root.title("Interest Calculator")
root.resizable(False, False)
root.geometry("420x260")

main_frame = ttk.Frame(root, padding="16")
main_frame.grid(row=0, column=0, sticky="NSEW")

principal_var = tk.StringVar()
rate_var = tk.StringVar()
time_var = tk.StringVar()
result_simple_var = tk.StringVar()
result_compound_var = tk.StringVar()

heading = ttk.Label(main_frame, text="Simple and Compound Interest Calculator", font=("Segoe UI", 12, "bold"))
heading.grid(row=0, column=0, columnspan=2, pady=(0, 12))

labels = ["Principal Amount", "Rate of Interest (%)", "Time Period (years)"]
variables = [principal_var, rate_var, time_var]

for index, (label_text, var) in enumerate(zip(labels, variables), start=1):
    label = ttk.Label(main_frame, text=label_text + ":")
    label.grid(row=index, column=0, sticky="W", pady=4)
    entry = ttk.Entry(main_frame, textvariable=var, width=28)
    entry.grid(row=index, column=1, sticky="EW", pady=4)

calculate_button = ttk.Button(main_frame, text="Calculate", command=calculate_interest)
calculate_button.grid(row=4, column=0, columnspan=2, pady=(14, 10), sticky="EW")

result_simple_label = ttk.Label(main_frame, textvariable=result_simple_var, foreground="#064" )
result_simple_label.grid(row=5, column=0, columnspan=2, sticky="W", pady=(4, 2))

result_compound_label = ttk.Label(main_frame, textvariable=result_compound_var, foreground="#006064")
result_compound_label.grid(row=6, column=0, columnspan=2, sticky="W")

# Focus first input field
main_frame.columnconfigure(1, weight=1)
root.mainloop()
