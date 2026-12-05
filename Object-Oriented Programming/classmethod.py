# Function: classmethod()
# Category: Object-Oriented Programming / Decorators
# Description: Converts a method into a class method that
#              receives the class as its first argument.
# Syntax: @classmethod or classmethod(function)
# Parameters: function (the method to be converted).
# Returns: classmethod object.
# Behavior: Receives cls instead of self as the first argument.
#           Can be called through a class or an instance.
#           Receives the subclass when called through a subclass.
# Applications: Alternative constructors, factory methods,
#               and accessing or modifying class-level attributes.
# Example:
#     @classmethod
#     def get_class_name(cls):
#         return cls.__name__

class Hardware:
    def __init__(self, name, manufacturer, temperature):
        self.name = name
        self.manufacturer = manufacturer
        self.temperature = temperature

    @classmethod
    def from_dictionary(cls, data: dict):
        return cls(data["name"], data["manufacturer"], data["temperature"])

cpu = Hardware.from_dictionary({
    "name": "Ryzen 7 3700X",
    "manufacturer": "AMD",
    "temperature": 65
})

gpu = Hardware.from_dictionary({
    "name": "GTX 1070",
    "manufacturer": "NVIDIA",
    "temperature": 72
})

print(cpu.name)           # Ryzen 7 3700X
print(cpu.manufacturer)   # AMD
print(cpu.temperature)    # 65

print(gpu.name)           # GTX 1070
print(gpu.manufacturer)   # NVIDIA
print(gpu.temperature)    # 72

print(isinstance(cpu, Hardware))  # True
print(isinstance(gpu, Hardware))  # True
print(cpu is gpu)                 # False


# Verify that the regular constructor still works.
ram = Hardware("DDR4", "Corsair", 35)

print(ram.name)           # DDR4
print(ram.manufacturer)   # Corsair
print(ram.temperature)    # 35