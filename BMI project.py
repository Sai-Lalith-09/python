weight=float(input("Enter weight in kg: "))
height= float(input("Enter height in m: "))

bmi=round(weight/height**2)

if bmi<18.5:
    print(f"your bmi is {bmi} and you are underweight")
elif bmi<25:
    prin(f"your bmi is {bmi} and you are healthy weight")
elif bmi<30:
    print(f"your bmi id {bmi} and you are over weight")
else:
    print(f"your bmi is {bmi} and you are obesity")
