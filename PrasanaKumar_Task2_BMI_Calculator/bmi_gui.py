import tkinter as tk

def calculate_bmi():
    try:
        name = entry_name.get()
        weight = float(entry_weight.get())
        height = float(entry_height.get())

        if weight <= 0 or height <= 0:
            result_label.config(text="Enter valid values!", fg="red")
            return

        bmi = weight / (height ** 2)
        bmi = round(bmi, 2)

        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 24.9:
            category = "Normal"
        elif bmi < 29.9:
            category = "Overweight"
        else:
            category = "Obese"

        result_label.config(
            text=f"Name: {name}\nBMI: {bmi} | {category}",
            fg="blue"
        )

        # Save data to CSV
        with open("bmi_data.csv", "a") as f:
            f.write(f"{name},{weight},{height},{bmi},{category}\n")

    except:
        result_label.config(text="Invalid input!", fg="red")

# Main window
root = tk.Tk()
root.title("BMI Calculator")
root.geometry("450x450")
root.configure(bg="#e6f2ff")

# Title
tk.Label(
    root,
    text="BMI CALCULATOR",
    font=("Arial", 20, "bold"),
    bg="#e6f2ff"
).pack(pady=10)

# Name
tk.Label(root, text="Enter Name", bg="#e6f2ff").pack()
entry_name = tk.Entry(root)
entry_name.pack(pady=5)

# Weight
tk.Label(root, text="Enter Weight (kg)", bg="#e6f2ff").pack()
entry_weight = tk.Entry(root)
entry_weight.pack(pady=5)

# Height
tk.Label(root, text="Enter Height (m)", bg="#e6f2ff").pack()
entry_height = tk.Entry(root)
entry_height.pack(pady=5)

# Button
tk.Button(
    root,
    text="SUBMIT / CALCULATE",
    font=("Arial", 12, "bold"),
    bg="green",
    fg="black",
    command=calculate_bmi
).pack(pady=15)

# Result
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 14, "bold"),
    bg="#e6f2ff"
)
result_label.pack(pady=20)

root.mainloop()