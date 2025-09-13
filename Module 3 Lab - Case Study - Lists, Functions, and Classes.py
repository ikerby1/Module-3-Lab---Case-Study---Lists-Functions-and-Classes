# Isaiah Kerby
# Module 3 Lab - Case Study - Lists, Functions, and Classes
# Accepts user input for a car's make, model, year, and color
# Displays the car's information back to the user

# superclass vehicle
class Vehicle:
    def __init__(self, vehicle_type):
        self.vehicle_type = vehicle_type

# subclass car inheriting from vehicle
class Car(Vehicle):
    def __init__(self, year, make, model, doors, roof):
        super().__init__("Car") # Initialize the vehicle type
        self.year = year
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof

    def display_info(self):
        print("\nVehicle Information:")
        print(f"    Vehicle Type: {self.vehicle_type}")
        print(f"    Year: {self.year}")
        print(f"    Make: {self.make}")
        print(f"    Model: {self.model}")
        print(f"    Number of Doors: {self.doors}")
        print(f"    Type of Roof: {self.roof}")
        return 
    
    def get_car_info():
        year = input("Enter the car's year: ")
        make = input("Enter the car's make: ")
        model = input("Enter the car's model: ")
        doors = input("Enter the number of doors (2 or 4): ")
        roof = input("Enter the type of roof (solid or sunroof): ")
        return Car(year, make, model, doors, roof)
    
# main program loop
cars = []
while True:
    car = Car.get_car_info()
    cars.append(car)
    another = input("Do you want to enter another car? (yes/no): ").strip().lower()
    if another != 'yes':
        break
print("\nYou entered the following cars:")
for car in cars:
    car.display_info()