
# Program 206: Polymorphism in Python

# Create the first class
class Dog:

    # Define sound method
    def sound(self):
        print("Dog barks")


# Create the second class
class Cat:

    # Define sound method
    def sound(self):
        print("Cat meows")


# Create objects of both classes
dog = Dog()
cat = Cat()

# Call the same method using different objects
dog.sound()
cat.sound()


# Expected Output:
# Dog barks
# Cat meows
