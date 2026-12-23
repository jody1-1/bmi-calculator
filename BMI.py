def calculate_bmi(weight,height):
    return weight / (height ** 2)

def get_category(bmi):
    if bmi < 18.5:
        return "underweight"
    elif bmi < 25:
        return "normal weight"
    elif bmi < 30:
        return "overweight"
    else:
        return "obesity"

weight = float(input("enter your weight (kg): "))
height = float(input("enter your height (m): "))

bmi = calculate_bmi(weight, height)
print(f"your BMI is {bmi:.1f}")
print(f"Category: {get_category(bmi)}")
