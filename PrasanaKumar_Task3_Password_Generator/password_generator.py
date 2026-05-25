import tkinter as tk
import random
import string


# Generate Password
def generate_password():

    password_length = length_entry.get()

    # Check valid number
    if password_length.isdigit() == False:
        result_label.config(text="Enter valid number")
        return

    password_length = int(password_length)

    characters = ""

    # Include letters
    if letters_var.get() == 1:
        characters += string.ascii_letters

    # Include numbers
    if numbers_var.get() == 1:
        characters += string.digits

    # Include symbols
    if symbols_var.get() == 1:
        characters += string.punctuation

    # Check options selected
    if characters == "":
        result_label.config(text="Select at least one option")
        return

    password = ""

    # Generate password
    for i in range(password_length):
        password += random.choice(characters)

    # Show password
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

    result_label.config(text="Password Generated")


# Copy Password
def copy_password():

    password = password_entry.get()

    root.clipboard_clear()
    root.clipboard_append(password)

    result_label.config(text="Password Copied")


# Main Window
root = tk.Tk()

root.title("Password Generator")
root.geometry("400x500")
root.config(bg="black")


# Heading
heading = tk.Label(
    root,
    text="Random Password Generator",
    bg="black",
    fg="white",
    font=("Arial", 18, "bold")
)

heading.pack(pady=20)


# Length Label
length_label = tk.Label(
    root,
    text="Enter Password Length",
    bg="black",
    fg="white",
    font=("Arial", 12)
)

length_label.pack()


# Length Entry
length_entry = tk.Entry(
    root,
    font=("Arial", 12),
    justify="center",
    width=20
)

length_entry.pack(pady=10)


# Checkbutton Variables
letters_var = tk.IntVar(value=1)
numbers_var = tk.IntVar(value=1)
symbols_var = tk.IntVar(value=1)


# Letters Checkbox
letters_check = tk.Checkbutton(
    root,
    text="Include Letters",
    variable=letters_var,
    bg="black",
    fg="white",
    selectcolor="black",
    font=("Arial", 11)
)

letters_check.pack(pady=5)


# Numbers Checkbox
numbers_check = tk.Checkbutton(
    root,
    text="Include Numbers",
    variable=numbers_var,
    bg="black",
    fg="white",
    selectcolor="black",
    font=("Arial", 11)
)

numbers_check.pack(pady=5)


# Symbols Checkbox
symbols_check = tk.Checkbutton(
    root,
    text="Include Symbols",
    variable=symbols_var,
    bg="black",
    fg="white",
    selectcolor="black",
    font=("Arial", 11)
)

symbols_check.pack(pady=5)


# Generate Button
generate_button = tk.Button(
    root,
    text="Generate Password",
    command=generate_password,
    font=("Arial", 13, "bold"),
    width=22,
    height=2
)

generate_button.pack(pady=20)


# Password Output Entry
password_entry = tk.Entry(
    root,
    width=30,
    font=("Arial", 14),
    justify="center"
)

password_entry.pack(pady=10)


# Copy Button
copy_button = tk.Button(
    root,
    text="Copy Password",
    command=copy_password,
    font=("Arial", 13, "bold"),
    width=22,
    height=2
)

copy_button.pack(pady=10)


# Result Label
result_label = tk.Label(
    root,
    text="",
    bg="black",
    fg="yellow",
    font=("Arial", 11)
)

result_label.pack(pady=10)


# Run Window
root.mainloop()