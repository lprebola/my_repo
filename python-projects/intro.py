print("Hello World")
# this is a comment like //
'''
this is like
/*
comment line
*/
'''

x = 100
y = 5.5
x = "hello"
print(x)

x = 100 + 1
x = 100 / 10
print(int(x))
print(x)
x=100//10
print(x)
x=101%10
min_val = min([1, 2, 3, 4, 5])
print(min_val)

x=2**4
x=pow(2,5)

if x>10:
    x = 5
    y = 10

if(x>20 and y<5):
    print("x greater than 10")
    y=10

if(x>10 or y==10):
    print("10")

if(x<0):
    x=0
elif(x>10):
    x=0
else:
    x=100

print()

for i in range(5):
    print(i)

list=[1,2,3,4,5]

print()

for i in range(1, len(list), 2):
    print(i, list[i])

print()

for i in range(1,5):
    print(i)

print()

for i in range(len(list)-1, -1, -1):
    print(i, list[i])


for i, val in enumerate(list):
    print(i,val)

print()

for val in list:
    print(val)

num = 0
while num < 10:
    print(num)
    num += 1

print()
print()

def hello():
    print("Hello World")
hello()

def greeting(name = "Alice"):
    print("Hello", name)
greeting("Bob")
greeting()