#BMI calculator and interpretation

def calculate_body_mass_index(): 
#Input Weight and Height from User
    weight_kg = float(input("Please enter your weight in kg: "))
    height_m = float(input("Please enter your height in meter: "))

#Calculate BMI
    BMI = weight_kg/(height_m**2) 

#Print BMI
    print(f"Your Body Mass Index (BMI) is {BMI: .2f}.")

#BMI Interpretation
    if BMI < 18.5:
        print("The person is Underweight.")
    elif BMI <= 24.9:
        print("The person is of normal weight.")
    elif BMI <= 29.9:
        print("The person is overweighted.")
    else:
        print("The person is Obese.")

#Call the function
calculate_body_mass_index()
