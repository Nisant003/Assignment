username = str(input("Enter Username : "))
password = str(input("Enter your password : "))
if username == "admin" :
    if password == "ad123" :
        print("Access Granted: Faculty Dashboard")
    else:
        print("Invalid Credentials. Please try again !!")
elif username == "student" :
    if password == "st2026" :
        print("Access Granted: Notes and Practice Questions.")
    else:
        print("Invalid Credentials. Please try again !!")
else:
    print("Invalid Credentials. Please try again !!")



# Q5.
input_color =str(input("Enter color : " ))
color = input_color.title()
if color == "Red" :
    print(" Stop")
elif color == "Yellow":
    print("Get Ready !! ")
elif color == "Green" :
    print("Go")
else:
    print("Invalid Color !!!")


#Q6.
number = int(input("Enter number 1-4  : "))
match number:
    case 1 :
        print("spring")
    case 2 :
        print("Summer ")
    case 3 :
        print("Autumn")
    case 4 :
        print("Winter")

#Q7

age = int(input("Enter your age : "))
if age >=21 or age <=60 :
    income = int("Monthly Income : ")
    if income >= 30000 :
        credit = int(input("Your credit score : "))
        if credit >= 700:
            print("Loan Approved")

else:
    print("Not Approved !! ")

#Q8

age = int(input("Enter age : "))
member = False
if 12 < age <= 60 :
    is_member =str(input("Are you Member (y/n) :"))
    if member == "y":
        member = True
        if member:
            print("Ticket Price : Rs. 150")
        else:
            print("Ticket Price: Rs. 200")
elif age > 60 :
    print("Ticket Price : Rs. 100")
else:
    print("Ticket is free. ")

#Q9
salary = float(input("Enter salary: "))
years = int(input("Enter years of service: "))

if years > 5:
    bonus = salary * 0.05
    print("Bonus Amount =", bonus)

else:
    print("No bonus")

#Q10.
radius = float(input("Enter radius: "))

area = 3.14 * radius **2

print("Area of circle =", area)

#Q11
age = int(input("Enter age: "))
gender = input("Enter gender (m/f): ")
days = int(input("Enter number of days worked: "))
if age >= 18 and age < 30:
    if gender == "m":
        wage = 700
    elif gender == "f":
        wage = 750
    else:
        print("Invalid gender")
        wage = 0
elif age >= 30 and age <= 40:
    if gender == "m":
        wage = 800
    elif gender == "f":
        wage = 850
    else:
        print("Invalid gender")
        wage = 0
else:
    print("Age not allowed")
    wage = 0
total = wage * days
print("Total wages =", total)

#Q12.
number = int(input("Enter a number: "))
if number % 3 == 0 and number % 5 == 0:
    print("Fizz Buzz")
elif number % 3 == 0:
    print("Fizz")
elif number % 5 == 0:
    print("Buzz")
else:
    print(number)


#Q13.
units = int(input("Enter electricity usage: "))

if units < 100:
    cost = units * 5
elif units <= 300:
    cost = (100 * 5) + ((units - 100) * 8)
else:
    cost = (100 * 5) + (200 * 8) + ((units - 300) * 10)
print("Electricity Bill = Rs.", cost)

#Q14.
player1 = input("Player 1 enter move: ")
player2 = input("Player 2 enter move: ")
if player1 == player2:
    print("Tie")
elif player1 == "rock" and player2 == "scissors":
    print("Player 1 wins")
elif player1 == "paper" and player2 == "rock":
    print("Player 1 wins")
elif player1 == "scissors" and player2 == "paper":
    print("Player 1 wins")
else:
    print("Player 2 wins")

#Q15.
number = int(input("Enter number: "))
if number > 0:
    if number % 2 == 0:
        print("Positive Even Number")
    else:
        print("Positive Odd Number")
else:
    print("Number is not positive")

#Q16.
total_amount = float(input("Enter total amount: "))
is_member = input("Are you a member? (y/n): ")
if total_amount > 1000 and is_member == "y":
    final_amount = total_amount - (total_amount * 0.20)
elif total_amount > 1000 and is_member == "n":
    final_amount = total_amount - (total_amount * 0.10)
else:
    final_amount = total_amount
print("Final Amount =", final_amount)

#Q17.

earth_weight = float(input("Enter Earth weight: "))
planet = int(input("Enter planet number (1-7): "))
if planet == 1:
    gravity = 0.38
elif planet == 2:
    gravity = 0.91
elif planet == 3:
    gravity = 0.38
elif planet == 4:
    gravity = 2.34
elif planet == 5:
    gravity = 1.06
elif planet == 6:
    gravity = 0.92
elif planet == 7:
    gravity = 1.19
else:
    print("Invalid planet number")
    gravity = None

if gravity != None:
    destination_weight = earth_weight * gravity
    print("Weight on destination planet =", destination_weight)

#Q18.
sub1 = float(input("Enter marks of subject 1: "))
sub2 = float(input("Enter marks of subject 2: "))
sub3 = float(input("Enter marks of subject 3: "))
sub4 = float(input("Enter marks of subject 4: "))
total = sub1 + sub2 + sub3 + sub4
percentage = total / 4
print("Total Marks =", total)
print("Percentage =", percentage)
if percentage > 70:
    print("Distinction")
elif percentage > 60:
    print("First")
elif percentage > 40:
    print("Pass")
else:
    print("Fail")

#Q19.
is_valid = True
balance = 5000
correct_pin = 123

if is_valid:
    pin = int(input("Enter PIN: "))
    if pin == correct_pin:
        print("1. Withdraw")
        print("2. Check Balance")
        print("3. Exit")
        choice = int(input("Enter choice: "))
        if choice == 1:
            amount = float(input("Enter amount to withdraw: "))
            if amount <= balance:
                balance = balance - amount
                print("Remaining Balance =", balance)
            else:
                print("Insufficient Balance")
        elif choice == 2:
            print("Current Balance =", balance)
        elif choice == 3:
            print("Thank you for visiting")
        else:
            print("Invalid option")
    else:
        print("Wrong PIN")
else:
    print("Card is invalid")


#Q20.
print("Welcome to the Magic Forest")
direction = input("Go North or South? ").lower()
if direction == "north":
    route = input("Cross the river or follow the path? ").lower()
    if route == "follow the path":
        creature = input("Choose Fairy, Ogre, or Elf: ").lower()
        if creature == "elf":
            print("You Win")
        elif creature == "fairy":
            print("Game Over")
        elif creature == "ogre":
            print("Game Over")
        else:
            print("Invalid Choice. End.")
    elif route == "cross the river":
        print("Game Over")
    else:
        print("Invalid Choice. End.")
elif direction == "south":
    print("Game Over")
else:
    print("South. End.")


#Q21.
floor = int(input("Enter the floor no. : "))
weight =int()
is_door_close = ""
if 0 <= floor <= 10:
    weight = int(input("Enter your weight in Kg : "))
    if weight <= 500 :
        is_door_close = str(input("Is Door close (y/n) : "))
        if is_door_close == "y":
            print("Active Elevator Motion")
        else:
            print("Warning : Close the door !!!")
    else:
        print("Overweight : lift cant be moved")
else:
    print("Invalid Floor")



#Q22.
first_name = input("Enter first name: ")
last_name = input("Enter last name: ")
email = input("Enter email address: ")
re_email = input("Re-enter email address: ")
password = input("Enter new password: ")

if first_name == "" or not first_name.isalpha():
    print("Invalid first name")

elif last_name == "" or not last_name.isalpha():
    print("Invalid last name")

elif "@" not in email or "." not in email:
    print("Invalid email address")

elif re_email != email:
    print("Email does not match")

elif len(password) < 6:
    print("Password must be at least 6 characters")

else:
    print("Sign Up Successful")