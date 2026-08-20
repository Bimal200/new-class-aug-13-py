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





    


