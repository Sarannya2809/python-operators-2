weight = float(input("enter your weight in kg:"))
height= float(input("enter your height in cm:"))
BMI= weight/(height/100)**2
if BMI<=18.4:
    print("your underweight")
elif BMI<=24.9:
    print("your healthy")
elif BMI<=29.9:
    print("your overweight")
else:
    print("you are obese")