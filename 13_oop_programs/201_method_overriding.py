
# Program 201: Method Overriding

# Create the parent class
class Animal:

    # Parent class method
    def sound(self):
        print("Animals make different sounds")


# Create the child class
class Dog(Animal):

    # Override the parent class method
    def sound(self):
        print("Dog barks")


# Create an object of the parent class
animal = Animal()

# Call the parent class method
animal.sound()

# Create an object of the child class
dog = Dog()

# Call the overridden method
dog.sound()


# Expected Output:
# Animals make different sounds
# Dog barks
