import tkinter as tk
from tkinter import ttk

def convert():
    try:
        value = float(entry.get())
        from_unit = from_unit_var.get()
        to_unit = to_unit_var.get()

        units_to_m = {
            "Meters": 1,
            "Centimeters": 0.01,
            "Millimeters": 0.001,
            "Kilometers": 1000,
            "Inches": 0.0254,
            "Feet": 0.3048,
            "Yards": 0.9144,
            "Miles": 1609.34
        }

        meters = value * units_to_m[from_unit]
        result = meters / units_to_m[to_unit]

        result_label.config(text=f"{value} {from_unit} = {result:.4f} {to_unit}")
    except:
        result_label.config(text="Invalid Input!")

# Main window
root = tk.Tk()
root.title("Length Converter")
root.geometry("350x200")

# Input field
tk.Label(root, text="Enter Value:").pack(pady=5)
entry = tk.Entry(root, font=("Arial", 14))
entry.pack()

# Dropdowns
from_unit_var = tk.StringVar(value="Meters")
to_unit_var = tk.StringVar(value="Centimeters")
units = ["Meters", "Centimeters", "Millimeters", "Kilometers", "Inches", "Feet", "Yards", "Miles"]

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="From:").grid(row=0, column=0, padx=5)
from_menu = ttk.Combobox(frame, textvariable=from_unit_var, values=units, state="readonly")
from_menu.grid(row=0, column=1)

tk.Label(frame, text="To:").grid(row=0, column=2, padx=5)
to_menu = ttk.Combobox(frame, textvariable=to_unit_var, values=units, state="readonly")
to_menu.grid(row=0, column=3)

# Convert button
tk.Button(root, text="Convert", command=convert, bg="lightblue", font=("Arial", 12)).pack(pady=5)

# Result
result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack()

root.mainloop()
