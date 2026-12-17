
# Program 198: Multiple Inheritance

# Create the first parent class
class Father:

    def father_hobby(self):
        print("Father likes cricket")


# Create the second parent class
class Mother:

    def mother_hobby(self):
        print("Mother likes cooking")


# Create a child class inheriting both parent classes
class Child(Father, Mother):

    def child_hobby(self):
        print("Child likes painting")


# Create an object of the Child class
child = Child()

# Call the first parent class method
child.father_hobby()

# Call the second parent class method
child.mother_hobby()

# Call the child class method
child.child_hobby()


# Expected Output:
# Father likes cricket
# Mother likes cooking
# Child likes painting
