a ="true"
a ='bimal'
a ='hello'
a = ''
print(type(a))

a = True
a = None
a = 3.4
print(type(a))

a = 'bimal'
a = '10'
print("before type casting", type(a))

b = int(a)
print("after type casting", type(b))

a = 10
print(isinstance(a, int))

a = 10
b = 3
print(a // b)

# flood division //
print(10 // 3)

print(10 % 3)
print(10 ** 3)

# + *
print('hello' + 'world')
print('hello' + str(3))
print('hello' + str(3.4))
print('hello' + str(float(True)))

# *
print('hello' * 23)

a = input("enter your number: ")
b = input("enter your number: ")
print(a+b)
print("enter use", a,type(a))
print("enter use", b,type(b))

fname = "bimal"
lname = "sah"
age = 23
address = "kathmandu"
print("my name is", fname,"my last name is", lname, "my age is", age, "my address is", address)
print(f"my name is {fname} my last name is {lname} my age is {age} my address is {address}")