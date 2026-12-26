# Classes and Object

class Car: #blueprint of an object 
    pass

honda = Car()
mercedes = Car()  #creating two objects

honda.model = "City"
mercedes.model = "AMG"   #Two attributes of the respective objects

print(honda.model)
print(mercedes.model)

mercedes.model="S-Class"
print(mercedes.model)

