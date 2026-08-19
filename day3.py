#print(2 == "2")
#print(2!= "2")
#print(2 > 3)
#print(2 < 3)
#print(2 >= 3)
#print(2 <= 3)
#print(2 is 3)
#print(2 is not 3)
#print(2 is 2)
#print(2 is not 2)
#print("Bimal" == "bimal")
# And,Or,Not
# And all the condition true is called And( if one condition false is called And)
# OR any one condition true is called OR(all condition false is called OR)
# Not negates the boolean value(reverses the boolean value)

#print(2 == 2 and 3 == 3)
#print(2 == 2 or 3 == 3)
#print(not (2 == 2))

#print(True and True)
#print(True and False)
#print(True or True)
#print(True or False)
#print(not (True))

#print(2==2 and True)
#print(2>2 and 10<0)

# if condition
if(2==2):
    print("condition is true")
if(1==2):
    print("condition is true")
else:
    print("condition is false")

a = 10
if(a>10):
    print("a is greater than 10")
else:
    print("a is less than 10")


a = 10
if(a%2==0):
    print("a is even number")
else:
    print("a is odd number")
a = 10
if(a*2==100):
    print("a is even number")
else:
    print("a is odd number")

a = int(input("enter your number: "))
if(a%2==0):
    print(f"{a} is even number")
else:
    print(f"{a} is odd number")

# Multiple if else condition
a = int(input("enter your number: "))
if(a%3==0):
    print(f"{a} is divisible by 3")
elif(a%2==0):
    print(f"{a} is even number")
else:
    print(f"{a} is odd number")



a = int(input("enter your mark: "))
if(a>=80):
    print(f"{a} is A+ grade")
elif(a>=70):
    print(f"{a} is A grade")
elif(a>=60):
    print(f"{a} is B grade")
elif(a>=50):
    print(f"{a} is C grade")
else:
    print(f"{a} is not completed grade fail")

