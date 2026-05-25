try:
    weight = float(input("Enter weight (kg): "))
    height = float(input("Enter height (m): "))

    if weight <= 0 or height <= 0:
        print("Invalid input")
    else:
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

        print("BMI:", bmi)
        print("Category:", category)

except ValueError:
    print("Enter valid numbers only")