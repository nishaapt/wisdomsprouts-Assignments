#1. Check whether a number is positive, negative, or zero
num = float(input("Enter a number: "))
if num > 0:
    print("The number is positive.")
elif num < 0:
    print("The number is negative.")
else:
    print("The number is zero.")

#2. Check whether a number is even or odd
num = int(input("Enter an integer: "))
if num % 2 == 0:
    print("The number is even.")
else:
   print("The number is odd.")

#3. Find the greater of two numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
if num1 > num2:
    print("The first number is greater.")
elif num2 > num1:
    print("The second number is greater.")
else:
    print("Both numbers are equal.")

#4. Find the greatest of three numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
num3 = float(input("Enter the third number: "))
if num1 >= num2 and num1 >= num3:
    print("The first number is the greatest.")
elif num2 >= num1 and num2 >= num3:
    print("The second number is the greatest.")
else:
    print("The third number is the greatest.")

#5. Check voting eligibility (age 18 or above)
age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")

#6.Check whether a year is a leap year.
year = int(input("Enter a year: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")

#7. Check whether a character is vowel or consonant
char = input("Enter a character: ").lower()
if char in 'aeiou':
    print(f"{char} is a vowel.")
elif char.isalpha():
    print(f"{char} is a consonant.")
else:
    print(f"{char} is not a valid alphabet character.")

#8. Check whether a number is divisible by 5 and 11
num = int(input("Enter a number: "))

if num % 5 == 0 and num % 11 == 0:
    print("Divisible by both 5 and 11")
else:
    print("Not divisible by both 5 and 11")

#9. Check whether a number is a multiple of both 3 and 7
num = int(input("Enter a number: "))

if num % 3 == 0 and num % 7 == 0:
    print("Multiple of both 3 and 7")
else:
    print("Not a multiple of both 3 and 7")

#10. Assign grades based on marks
marks = float(input("Enter your marks: "))
if marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
elif marks >= 60:
    print("Grade: D")
else:
    print("Grade: F")

#11. Check whether a character is uppercase or lowercase
ch = input("Enter a character: ")

if ch.isupper():
    print("Uppercase character")
elif ch.islower():
    print("Lowercase character")
else:
    print("Not an alphabet character")

# 12. Check whether an alphabet is a vowel using if-
ch = input("Enter an alphabet: ").lower()

if ch == 'a':
    print("Vowel")
elif ch == 'e':
    print("Vowel")
elif ch == 'i':
    print("Vowel")
elif ch == 'o':
    print("Vowel")
elif ch == 'u':
    print("Vowel")
else:
    print("Consonant")

#13. Check whether three sides can form a triangle
a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

if a + b > c and a + c > b and b + c > a:
    print("Triangle is possible")
else:
    print("Triangle is not possible")

#14. Determine the type of triangle
a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

if a == b and b == c:
    print("Equilateral triangle")
elif a == b or b == c or a == c:
    print("Isosceles triangle")
else:
    print("Scalene triangle")

#15. Find the largest among four numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
d = int(input("Enter fourth number: "))

if a >= b and a >= c and a >= d:
    print("Largest number:", a)
elif b >= a and b >= c and b >= d:
    print("Largest number:", b)
elif c >= a and c >= b and c >= d:
    print("Largest number:", c)
else:
    print("Largest number:", d)

#16. Check whether a number is a three-digit number

num = int(input("Enter a number: "))

if num >= 100 and num <= 999 or num >= -999 and num <= -100:
    print("Three-digit number")
else:
    print("Not a three-digit number")

#17. Calculate electricity bill using slab rates
units = int(input("Enter electricity units: "))

if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = (100 * 5) + (units - 100) * 7
else:
    bill = (100 * 5) + (100 * 7) + (units - 200) * 10

print("Electricity bill: Rs.", bill)

#18. Calculate income tax based on income slabs
income = float(input("Enter annual income: "))

if income <= 250000:
    tax = 0
elif income <= 500000:
    tax = (income - 250000) * 0.05
elif income <= 1000000:
    tax = (250000 * 0.05) + (income - 500000) * 0.10
else:
    tax = (250000 * 0.05) + (500000 * 0.10) + (income - 1000000) * 0.20

print("Income tax:", tax)

#19. Check if a student passes (minimum 35 in each subject)
m1 = int(input("Enter marks in subject 1: "))
m2 = int(input("Enter marks in subject 2: "))
m3 = int(input("Enter marks in subject 3: "))

if m1 >= 35 and m2 >= 35 and m3 >= 35:
    print("Student passes")
else:
    print("Student fails")

#20. Check whether a number is within a given range
num = int(input("Enter a number: "))

if num >= 10 and num <= 50:
    print("Number is within the range")
else:
    print("Number is outside the range")

#21. Simple calculator using if-elif-else
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")

if op == '+':
    print("Addition:", a + b)
elif op == '-':
    print("Subtraction:", a - b)
elif op == '*':
    print("Multiplication:", a * b)
elif op == '/':
    if b != 0:
        print("Division:", a / b)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid operator")


#22. Check whether a year is a century leap year
year = int(input("Enter a year: "))

if year % 100 == 0 and year % 400 == 0:
    print("Century leap year")
elif year % 100 == 0:
    print("Century year but not a leap year")
else:
    print("Not a century year")

#23. Determine the season based on month number
month = int(input("Enter month number (1-12): "))

if month == 3 or month == 4 or month == 5:
    print("Summer season")
elif month == 6 or month == 7 or month == 8 or month == 9:
    print("Rainy season")
elif month == 10 or month == 11:
    print("Post-monsoon season")
elif month == 12 or month == 1 or month == 2:
    print("Winter season")
else:
    print("Invalid month")


#24. Find the number of days in a month
month = int(input("Enter month number (1-12): "))
year = int(input("Enter year: "))

if month == 1 or month == 3 or month == 5 or month == 7 or month == 8 or month == 10 or month == 12:
    print("31 days")
elif month == 4 or month == 6 or month == 9 or month == 11:
    print("30 days")
elif month == 2:
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        print("29 days")
    else:
        print("28 days")
else:
    print("Invalid month")


#25. Check whether a password meets minimum conditions
password = input("Enter password: ")

if len(password) >= 8 and any(ch.isdigit() for ch in password):
    print("Valid password")
else:
    print("Invalid password")
    print("Password must contain at least 8 characters and one digit")

#26. Determine ticket price based on age category
age = int(input("Enter age: "))

if age < 5:
    print("Ticket price: Free")
elif age <= 17:
    print("Ticket price: Rs. 100")
elif age <= 59:
    print("Ticket price: Rs. 200")
else:
    print("Ticket price: Rs. 150")

#27. Calculate discount based on purchase amount
purchase_amount = float(input("Enter purchase amount: "))

if purchase_amount >= 1000:
    discount = 0.2 * purchase_amount
    print("Discount: Rs.", discount)
else:
    print("No discount")

#28. Driving license eligibility (age and eyesight)
age = int(input("Enter age: "))
eyesight = input("Is eyesight normal? (yes/no): ").lower()

if age >= 18 and eyesight == "yes":
    print("Eligible for driving license")
else:
    print("Not eligible for driving license")


#29. Create a login system with username and password validation
correct_username = "admin"
correct_password = "12345"

username = input("Enter username: ")
password = input("Enter password: ")

if username == correct_username and password == correct_password:
    print("Login successful")
else:
    print("Invalid username or password")


#30. Menu-driven calculator using if-elif-else
while True:
    print("\n----- MENU -----")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Addition:", a + b)

    elif choice == 2:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Subtraction:", a - b)

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Multiplication:", a * b)

    elif choice == 4:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        if b != 0:
            print("Division:", a / b)
        else:
            print("Cannot divide by zero")

    elif choice == 5:
        print("Exiting program...")
        break

    else:
        print("Invalid choice")