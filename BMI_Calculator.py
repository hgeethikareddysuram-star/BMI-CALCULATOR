import tkinter as tk
from tkinter import messagebox

# Create main window
root = tk.Tk()
root.title("BMI Calculator")
root.geometry("400x300")

# Height input
height_label = tk.Label(root, text="Enter Height (cm):")
height_label.pack(pady=5)
height_entry = tk.Entry(root)
height_entry.pack(pady=5)

# Weight input
weight_label = tk.Label(root, text="Enter Weight (kg):")
weight_label.pack(pady=5)
weight_entry = tk.Entry(root)
weight_entry.pack(pady=5)

# Function to calculate BMI
def calculate_bmi():
    try:
        height = float(height_entry.get())
        weight = float(weight_entry.get())
        bmi = weight / ((height / 100) ** 2)

        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi < 24.9:
            category = "Normal weight"
        elif 25 <= bmi < 29.9:
            category = "Overweight"
        else:
            category = "Obese"

        messagebox.showinfo("BMI Result", f"Your BMI is {bmi:.2f}\nCategory: {category}")
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers!")

# Button
calculate_button = tk.Button(root, text="Calculate BMI", command=calculate_bmi)
calculate_button.pack(pady=20)

# Run GUI
root.mainloop()
