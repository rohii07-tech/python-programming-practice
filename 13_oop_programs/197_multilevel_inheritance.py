
# Program 197: Multilevel Inheritance

# Create the first parent class
class Grandfather:

    def grandfather_property(self):
        print("Grandfather owns a house")


# Create Father class inheriting Grandfather
class Father(Grandfather):

    def father_property(self):
        print("Father owns a car")


# Create Son class inheriting Father
class Son(Father):

    def son_property(self):
        print("Son owns a laptop")


# Create an object of the Son class
son = Son()

# Call the Grandfather class method
son.grandfather_property()

# Call the Father class method
son.father_property()

# Call the Son class method
son.son_property()


# Expected Output:
# Grandfather owns a house
# Father owns a car
# Son owns a laptop
