# a = float(input("enter your GPA: "))
# if(a>=4 and a<=3.75):
#     if(a>=4):
#         print(f"{a} is A+ grade")
    
# elif(a>=3.75):
#     if(a>=3.75):
#       print(f"{a} is A grade")
# elif(a>=3.5):
#     if(a>=3.5):
#       print(f"{a} is A- grade")
    
# elif(a>=3.2):
#     if(a>=3.2):
#      print(f"{a} is B+ grade")
# elif(a>=3.0):
#     if(a>=3.0):
#       print(f"{a} is B grade")
# elif(a>=2.5):
#     if(a>=2.5):
#       print(f"{a} is C grade")
# else:
#     print(f"{a} is D grade")

# gender = input("enter your gender (M/F): ")
# Data = "Male" if gender == "M" else "Female"
# print(Data)

# input the number of electricity units consumed.
units = int(input("enter the number of electricity units consumed: "))
Amount = 0
if units <= 100:
    Amount = units * 4.5
    print(f"Your electricity bill is: {Amount}")
elif units > 100 and units <= 200:
    Amount = (100 * 4.5) + ((units - 100) * 6)
    print(f"Your electricity bill is: {Amount}")
if units > 100 and units <= 200:
    Amount = (100 * 4.5) + ((units - 100) * 6)
    print(f"Your electricity bill is: {Amount}")
elif units > 200 and units <= 300:
    Amount = (100 * 4.5) + (100 * 6) + ((units - 200) * 10)
    print(f"Your electricity bill is: {Amount}")

if units > 200 and units <= 300:
    Amount = (100 * 4.5) + (100 * 6) + ((units - 200) * 10)
    print(f"Your electricity bill is: {Amount}")
elif units > 300:
    Amount = (100 * 4.5) + (100 * 6) + (100 * 10) + ((units - 300) * 12)
    print(f"Your electricity bill is: {Amount}")
if units > 300:
    Amount = (100 * 4.5) + (100 * 6) + (100 * 10) + ((units - 300) * 12)
    print(f"Your electricity bill is: {Amount}")
elif units > 300:
    Amount = (100 * 4.5) + (100 * 6) + (100 * 10) + ((units - 300) * 12)
    print(f"Your electricity bill is: {Amount}")

# Login system Nested if else
username = input("enter your username: ")
password = input("enter your password: ")
if(username == "admin"):
    if(password == "admin123"):
        print("login successful")
    else:
        print("invalid password")

# list 
a = [1,2,3,4,5]
print(a)
print(type(a))

a =["hello", 1, 25, 2.5, True]
print(a[0])
print(a[-1])
print(len(a))

# Drving license eligibility
age = int(input("enter your age: "))
citizenship = input("enter your citizenship (yes/no): ")

if age >= 18:
    if citizenship.lower() == "yes":
        print("You are eligible for driving license")
    else:
        print("You are not eligible for driving license")
else:
    print("You are not eligible for driving license")

    #ATM Withdrawal
    balance= float(input("enter your balance: "))
    amount = float(input("enter the amount to withdraw: "))
    pin = input("enter your pin: ")
    if pin == "1234":
        if amount <= balance:
            balance -= amount
            print("withdrawal successful")
            print(f"remaining balance: {balance}")
            print(f"remaining balance: {balance}")
        else:
            print("Insufficient balance")
    else:
        print("Invalid pin")

    # College Admission
    percentage = float(input("enter your percentage: "))
    entrance_exam_score = float(input("enter your entrance exam score: "))
    interview_score = float(input("enter your interview score: "))

    if percentage >= 75:
        if entrance_exam_score >= 80:
            if interview_score >= 70:
                print("You are eligible for admission")
            else:
                print("You are not eligible for admission")
        else:
            print("You are not eligible for admission")

    #Online Shopping Discount
    total_amount = float(input("enter your total amount: "))
    customer_type = input("enter your customer type (regular/premium): ")
    coupon_code = input("do you have a coupon code? (if any): ")
    if amount >= 1000:
        dicount = 0
    elif amount >= 5000:
        dicount = 5
    elif amount >= 10000:
            dicount = 10
    else:
        dicount = 15
    # premium customer discount
    if customer_type.lower() == "premium":
        dicount += 5

    # coupon code discount
    if coupon_code.lower() == "yes":
        dicount += 3

    # maximum discount limit
    if dicount > 20:
        dicount = 20
    discount_amount = (dicount / 100) * total_amount
    final_amount = total_amount - discount_amount

    print("discount percentage: ", dicount, "%")
    print("discount amount: ", discount_amount)
    print("final amount to be paid: ", final_amount)

# Employee Bonus System
salary = float(input("enter your salary: "))
experience = int(input("enter your years of experience: "))
rating = float(input("enter your performance rating (1-5): "))
bonus_rate = 0
if experience >= 2:
    print("You are  not eligible for bonus")
elif experience >= 5:
    bonus_rate = 20
elif experience >= 4:
    bonus_rate = 15
elif experience >= 3:
    bonus_rate = 10
else:
    bonus_rate = 0
# Employees earning more than 100,000 get 5% less bonus
if salary > 100000:
    bonus_rate -= 5

bonus_amount = (bonus_rate / 100) * salary
final_salary = salary + bonus_amount

print("bonus percentage: ", bonus_rate, "%")
print("bonus amount: ", bonus_amount)
print("final salary after bonus: ", final_salary)

#Triangle Validator and Classifier
a = float(input("enter the first side of triangle: "))
b = float(input("enter the second side of triangle: "))
c = float(input("enter the third side of triangle: "))
# check wether the given sides can form a triangle or not
if a + b > c and a + c > b and b + c > a:
    print("The given sides can form a triangle")
    # classify the triangle
    if a == b == c:
        print("The triangle is equilateral")
    elif a == b or b == c or a == c:
        print("The triangle is isosceles")
    elif a != b and b != c and a != c:
        print("The triangle is scalene")
    else:
        print("it is not a triangle")
else:
    print("The given sides cannot form a triangle")

# Bank Loan Eligibility
age = int(input("enter your age: "))
income = float(input("enter your monthly income: "))
credit_score = int(input("enter your credit score: "))
existing_loans = input("do you have any existing loans? (yes/no): ")

if age >= 21 and age <= 60:
    if income >= 50000:
        if credit_score >= 700:
            if existing_loans == "yes":
                if credit_score >= 750:
                 print("You are eligible for a bank loan")
            else:
                print("You are not eligible for a bank loan due to credit score being less than 700")
        else:
            print("You are not eligible for a bank loan due to your income being less than 50000")
    else:
        print("You are not eligible for a bank loan due to your age being outside the range of 21 to 60")
# Railway Ticket Fare  
 #  
age = int(input("enter your age: "))
travel_class = input("enter your travel class (economy/business/first): ")  
distance = float(input("enter the distance to be traveled in km: "))
# Fare per kilometer
if travel_class == "1st":
    rate = 5
elif travel_class == "2nd":
    rate = 3
elif travel_class ==  "3rd":
    ratr = 2
else:
    rate = 0
if rate == 0:
    print("invalid travel")
# clculate the distance rate
else:
    fare = distance * rate
if age < 5:
    fare = 0
    print("chideren below 5 travel free.")
else:
        if age >= 5 and age <= 12:
            fare = fare * 0.50
            print("50% child discount applied.")

        elif age >= 13 and age <= 59:
            fare = fare
            print("Full fare applied.")

        else:
            fare = fare * 0.70
            print("30% seniro citizen discount")

        if  distance > 500:
            fare = fare * 1.10
            print("10% long-distance charge applied.")

        else:
            print("Final ticket fare : Rs.", fare)

# Electricity Bill + Customer Category
units = float(input("Enter units consumed: "))
category = input("Enter customer category (residential/commercial): ")
paid_on_time = input("Did you pay previous bills on time? (yes/no): ")

if category == "residential":

    rate = 10
    bill = units * rate

    if paid_on_time == "yes":
        bill = bill * 0.95
        print("5% on-time payment discount applied.")

    if units > 500:
        bill = bill * 1.10
        print("10% surcharge applied.")

    print("Final electricity bill: Rs.", bill)

elif category == "commercial":

    rate = 15
    bill = units * rate

    if paid_on_time == "yes":
        bill = bill * 0.98
        print("2% on-time payment discount applied.")

    if units > 500:
        bill = bill * 1.10
        print("10% surcharge applied.")

    print("Final electricity bill: Rs.", bill)

else:
    print("Error: Invalid customer category.")

#Scholarship Eligibility
percentage = float(input("Enter the student percentage: "))
income = float(input("Enter your family annual income: "))
attendance = float(input("Enter  the attendance percentage: "))
entrance = float(input("Enter  the entrance exam score: "))
disciplinary = input("Does the student have disciplinary issues? (yes/no): ")

if disciplinary == "yes":
    print("Student is not eligible for scholarship because of disciplinary issues.")

else:
    if percentage >= 75:

        if income < 500000:

            if attendance >= 85:

                if entrance >= 80:
                    print("Student is eligible for 100% scholarship.")

                elif entrance >= 70:
                    print("Student is eligible for 75% scholarship.")

                elif entrance >= 60:
                    print("Student is eligible for 50% scholarship.")

                else:
                    print("Student is not eligible because entrance score is below 60.")

            else:
                print("Student is not eligible because attendance is below 85%.")

        else:
            print("Student is not eligible because family income is Rs. 500,000 or more.")

    else:
        print("Student is not eligible because percentage is below 75%.")





    


