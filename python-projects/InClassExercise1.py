#Exercise 1
for i in range(1,20):
    if((i % 3) == 0):
        print(i)

print()

sum = 0
i = 0
#Exercise 2
while i <= 50:
    if((i % 2) == 0):
        sum += i
    i += 1
print(sum)

print()

#Exercise 3
numbers = [5, 8, 2, 15, 10, 3, 7]
for j in range(len(numbers)):
    if(numbers[j] > 5):
        print(numbers[j])

print()

#Challenge
lst = [1,2,3,4,5]
lst2 = []
lst2.append(lst[0])
for i in range(1,len(lst)):
    lst2.append(lst2[i-1]+lst[i])
print(lst2)

print()

#Functions
temp = []

def swap(lst):
    temp = lst[0]
    lst[0] = lst[len(lst)-1]
    lst[len(lst)-1] = temp

lst=[0,3,8,4,5]
swap(lst)
print(lst)






