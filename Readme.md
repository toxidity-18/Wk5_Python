# Python OOP Assignment

## Assignment 1: Smartphone Class
- Created a Smartphone class that inherits from Device
- Features:
  - Attributes: brand, model, storage, battery
  - Methods: device_info(), get_storage(), charge(), call()
  - Encapsulation: private storage with getter

Example:
phone1 = Smartphone("Apple", "iPhone 15", 256, "85%")
print(phone1.device_info())   # Apple iPhone 15
print(phone1.get_storage())   # Storage: 256GB

## Activity 2: Polymorphism
- Base class: Vehicle
- Subclasses: Car, Plane, Bicycle
- Each overrides move()

Example:
vehicles = [Car(), Plane(), Bicycle()]
for v in vehicles:
    print(v.move())

Output:
Driving on the road.
Flying in the sky.
Pedaling on the track.

## Key Concepts
- Classes & Objects
- Constructors (__init__)
- Inheritance
- Encapsulation
- Polymorphism

## Run
python smartphone.py
python polymorphism.py
