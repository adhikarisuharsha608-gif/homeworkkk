#4. Student Resourse Portal
username = input("Username: ")
password = input("Password: ")

if username == "admin" and password == "ad123":
    print("Faculty Dashboard")

elif username == "student" and password == "st2026":
    print("Notes and Practice Questions")

else:
    print("Wrong username or password")
    
# 5. Customer's Final Bill
Purchase_Amount= int(input("Enter the amount: "))
if Purchase_Amount > 5000:
    print("get a membership status")
    is_member = input("Are you a member? (yes/no): ")
    if is_member.lower() == "yes":
      print("you get a 30% discount")
    discount = Purchase_Amount * 0.30
    final_amount = Purchase_Amount - discount
    print(f"The final amount after discount is: {final_amount}")
else:
     print("No discount applied")
     final_amount = Purchase_Amount
     
     
# Magic Forest
print("Welcome to the Magic Forest")
direction = input("Which direction do you want to go? (north/south):")
if direction.lower() == "north":
    print("GAME OVER")

else:
    choice = input("Cross the river or follow the path? (cross/follow):")
    if choice.lower() == "cross":
        print("THE END")
    else:

        choose = input("Fairy, Orge, or Elf? (fairy/orge/elf):").lower()
        if choose== "fairy" or choose == "orge":
            print("GAME OVER")
        else:
            print("CONGRATS! YOU WON!")
            
            
# BMI Calculator
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

bmi = weight / (height ** 2)

if bmi < 18.5:
    status = "Underweight"
elif bmi <= 25:
    status = "Normal weight"
elif bmi <= 30:
    status = "Overweight"
else:
    status = "Obese"

print("Weight:", weight)
print("Height:", height)
print("BMI:", round(bmi, 1), status)


# Electricity Bill 
units = int(input("Enter units used: "))

if units < 100:
    bill = units * 5

elif units <= 300:
    bill = 100 * 5
    bill = bill + (units - 100) * 8

else:
    bill = 100 * 5
    bill = bill + 200 * 8
    bill = bill + (units - 300) * 10

print("Total Bill = Rs", bill)


# Store Discount
amount = float(input("Enter total purchase amount: "))
is_member = input("Are you a member? (True/False): ")

discount = 0

if amount > 1000:
    if is_member == "True":
        discount = 20
        print("20% discount applied")
    else:
        discount = 10
        print("10% discount applied")
else:
    print("No discount applied")

final_amount = amount - (amount * discount / 100)

print("Final amount =", final_amount)


# Weight Conversion
earthweight = int(input("Enter your Earth weight: "))
planet = int(input("Enter planet number (1-7): "))

if planet == 1:
    weight = earthweight * 0.38
    print("Planet: Mercury")

elif planet == 2:
    weight = earthweight * 0.91
    print("Planet: Venus")

elif planet == 3:
    weight = earthweight * 0.38
    print("Planet: Mars")

elif planet == 4:
    weight = earthweight * 2.53
    print("Planet: Jupiter")

elif planet == 5:
    weight = earthweight * 1.07
    print("Planet: Saturn")

elif planet == 6:
    weight = earthweight * 0.89
    print("Planet: Uranus")

elif planet == 7:
    weight = earthweight * 1.14
    print("Planet: Neptune")

else:
    print("Invalid planet number")
    weight = None

if planet >= 1 and planet <= 7:
    print("Your weight on that planet is:", weight)
    
    
    
# positive negative then even or odd

num = int(input("Enter a number: "))

if num > 0:
    if num % 2 == 0:
        print("The number is positive and even.")
    else:
        print("The number is positive and odd.")
else:
    print("The number is not positive.")
    
    
# Elevator System
floor = int(input("Enter desired floor (0-10): "))
weight = float(input("Enter total weight (kg): "))
door = input("Is the door closed? (yes/no): ")

if floor < 0 or floor > 10:
    print("INVALID FLOOR")

elif weight > 500:
    print("OVERWEIGHT: LIFT CANNOT MOVE")

elif door.lower() != "yes":
    print("WARNING: CLOSE THE DOOR")

else:
    print("ACTIVATE ELEVATOR MOTION")
    