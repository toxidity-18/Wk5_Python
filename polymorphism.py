# Class Assignement : Polymorphism Example with Vehicles

class Vehicle:
    def move(self):
        # Default behavior (can be overridden)
        return "This vehicle moves."


class Car(Vehicle):
    def move(self):
        return "Driving on the road."


class Plane(Vehicle):
    def move(self):
        return "Flying in the sky."


class Bicycle(Vehicle):
    def move(self):
        return "Pedaling on the track."


# Example usage
vehicles = [Car(), Plane(), Bicycle()]

# Loop through and call move() on each
for v in vehicles:
    print(v.move())
