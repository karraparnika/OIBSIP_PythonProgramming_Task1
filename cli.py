def calculate_bmi(weight, height):
    height = height / 100
    return weight / (height ** 2)

def get_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"

def advice(bmi):
    if bmi < 18.5:
        return "Eat nutritious food 🍎"
    elif bmi < 25:
        return "Good health 👍 Maintain it"
    elif bmi < 30:
        return "Start exercise 🏃"
    else:
        return "Consult doctor 🩺"

print("=== BMI CALCULATOR PROJECT ===")

while True:
    try:
        weight = float(input("\nEnter weight (kg): "))
        height = float(input("Enter height (cm): "))

        if weight <= 0 or height <= 0:
            print("Invalid input! Try again.")
            continue

        bmi = calculate_bmi(weight, height)
        category = get_category(bmi)

        print("\n----- RESULT -----")
        print("BMI:", round(bmi, 2))
        print("Category:", category)
        print("Advice:", advice(bmi))

    except ValueError:
        print("Please enter numbers only!")
        continue

    choice = input("\nDo you want to continue? (y/n): ")
    if choice.lower() != 'y':
        break

print("\nThank you for using BMI Calculator!")

