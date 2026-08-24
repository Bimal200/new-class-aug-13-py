

# slicing
a = ["hello", 1, 2, 3, 4, 5, "namaste", "nepal"]

print(a[0:4])
print(a[:])
print(a[2:6])
print(a[-2:-4])

# update
data = ["hello", 1, 2, 3, 4, 5, "namaste", "nepal"]
data[0]="update"
print(data)

#append
data = [1,2,3,4,5]
data.append(10)
print(data)

data = []
data.append(11)
print(data)

# insert
print('insert')
data =[2,3,4,5,6]
data.insert(10,1)

data.insert(4,100)
print(data)

# Extend
a = [1,2]
b = [3,4]

b.extend(a)

print(a)
print(b)

#concat
print("[-----------]")
a = [1,2]
b = [4,5]

print(a+b)

# del

data = ["hello", 1, 2, 3, 4, 5, "namaste", "nepal"]
del data (4)
print(data)

# pop

data = ["hello", 1, 2, 3, 4, 5, "namaste", "nepal"]
deleted = data.pop(5)
print(data)
print(deleted)

data = ["hello", 1, 2, 3, 4, 5, "namaste", "nepal"]
data.pop()

print(data)

#remove
data = [1, 2, 3, 4, 5, 6, 7]

data.remove(4)

print(data)

data = [1,2,3,4,5,[6,7,8,9],1]
print(len(data))

new = data [-2][4]
print(new)

a = {
    
    "name" :'bimal',
    "address" : 'janakpur'

}

print(a)
print(type(a))
print(a['name'])



