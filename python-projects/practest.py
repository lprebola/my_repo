#PRACTICE TEST
#1
def not_string(str):

    if(str[:3] == "not"):
        return str
    return "not" + str


print(not_string("cat"))
print(not_string("notdog"))


#2
def swap(lst):
    minlst = lst.index(min(lst))
    mins = min(lst)
    lst[minlst] = lst[0]
    lst[0] = mins
    return lst

print(swap([5, 4, 3, 2, 1]))

#3
def count_spaces(string):
    return sum(1 for ch in string if ch == " ")

print(count_spaces("he ll o th er e "))

#4
def sum67(nums):
    total = 0
    ignore = False

    for num in nums:
        if num == 6:
            ignore = True
        elif num == 7 and ignore:
            ignore = False
        elif not ignore:
            total += num
    return total

print(sum67([1, 2, 3, 6, 20, 7, 4]))


#5
def minmaxdiff(nums):
    return(max(nums) - min(nums))

print(minmaxdiff([1,2,3,4,8]))



#Part 2

class Car:
    def __init__(self, color, engine_type, gas_tank, odometer):
        self.color = color
        self.engine_type = engine_type
        self.gas_tank = gas_tank
        self.odometer = odometer
    
    def __str__(self):
        return self.color + " " + self.engine_type
    
    def drive(self):
        if self.engine_type == "4_cylinder":
            self.gas_tank -=3
            self.odometer += 90
        elif self.engine_type == "V8":
            self.gas_tank -= 4
            self.odometer += 50
        
    def get_gas_tank(self):
        return self.gas_tank
    
    def get_odometer(self):
        return self.odometer


car1 = Car("Red", "4_cylinder", 15, 10000)
car2 = Car("Blue", "V8", 18, 20000)
car3 = Car("Black", "4_cylinder", 12, 5000)

cars = [car1, car2, car3]

# Call methods on first car (index 0) and print
cars[0].drive()
print("Car 1:", cars[0])                       # calls __str__
print("Gas left:", cars[0].get_gas_tank())
print("Odometer:", cars[0].get_odometer())

# Call methods on second car (index 1) and print
cars[1].drive()
print("Car 2:", cars[1])
print("Gas left:", cars[1].get_gas_tank())
print("Odometer:", cars[1].get_odometer())

# Print third car (no drive yet)
print("Car 3:", cars[2])
print("Gas left:", cars[2].get_gas_tank())
print("Odometer:", cars[2].get_odometer())