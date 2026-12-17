
# Program 199: Hierarchical Inheritance

# Create the parent class
class Animal:

    # Common method inherited by all child classes
    def eat(self):
        print("Animals eat food")


# First child class
class Dog(Animal):

    def bark(self):
        print("Dog is barking")


# Second child class
class Cat(Animal):

    def meow(self):
        print("Cat is meowing")


# Third child class
class Cow(Animal):

    def moo(self):
        print("Cow is mooing")


# Create an object of Dog
dog = Dog()

# Call parent and child methods
dog.eat()
dog.bark()

print("----------------")

# Create an object of Cat
cat = Cat()

# Call parent and child methods
cat.eat()
cat.meow()

print("----------------")

# Create an object of Cow
cow = Cow()

# Call parent and child methods
cow.eat()
cow.moo()


# Expected Output:
# Animals eat food
# Dog is barking
# ----------------
# Animals eat food
# Cat is meowing
# ----------------
# Animals eat food
# Cow is mooing
