
# Program 209: Composition in Python

# Create an Engine class
class Engine:

    # Method to start the engine
    def start_engine(self):
        print("Engine started")


# Create a Car class
class Car:

    # Constructor
    def __init__(self):

        # Create an Engine object inside the Car class
        self.engine = Engine()

    # Method to start the car
    def start_car(self):

        # Access the Engine class method using its object
        self.engine.start_engine()

        print("Car is ready to drive")


# Create an object of Car
car = Car()

# Start the car
car.start_car()


# Expected Output:
# Engine started
# Car is ready to drive
