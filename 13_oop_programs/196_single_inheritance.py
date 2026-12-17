
# Program 196: Single Inheritance

# Create a parent class
class Animal:

    # Define a method in the parent class
    def eat(self):
        print("Animal is eating")


# Create a child class that inherits Animal
class Dog(Animal):

    # Define a method in the child class
    def bark(self):
        print("Dog is barking")


# Create an object of the child class
dog = Dog()

# Call the parent class method using the child object
dog.eat()

# Call the child class method
dog.bark()


# Expected Output:
# Animal is eating
# Dog is barking
