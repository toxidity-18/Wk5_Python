# Class Assignment: Smartphone 

# Parent class
class Device:
    def __init__(self, brand, model):
        # Attributes common to all devices
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"


# Child class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        # Call parent constructor
        super().__init__(brand, model)
        # Encapsulated attribute (private)
        self.__storage = storage
        self.battery = battery

    # Method to display storage (encapsulation example)
    def get_storage(self):
        return f"Storage: {self.__storage}GB"

    # Method to simulate charging
    def charge(self):
        return f"{self.device_info()} is charging..."

    # Method to make a call
    def call(self, contact):
        return f"Calling {contact} from {self.device_info()}..."


# Example usage
phone1 = Smartphone("Apple", "iPhone 15", 256, "85%")
phone2 = Smartphone("Samsung", "Galaxy S24", 512, "92%")

print(phone1.device_info())   
print(phone1.get_storage())   
print(phone1.charge())        
print(phone2.call("Samuel"))  