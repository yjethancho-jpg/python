height = float(input("Enter your height in cm:  "))
weight = float(input("Enter your weight in kg: " ))

bmi = weight/ (height/100)**2

print("your BMI is", bmi)

if bmi <= 18.5 :
    print("You are underweight")

elif bmi <=24.9:
    print("you are healthy")

elif bmi <=34.9:
    print("you are severely overweight")

else :
    print("you are severly obese")
