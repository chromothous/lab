# Function: delattr()
# Category: Object Inspection / Attribute Manipulation
# Description: Deletes a named attribute from an object.
# Syntax: delattr(object, name)
# Parameters: object (the object containing the attribute),
#             name (str representing the attribute name).
# Returns: None.
# Exceptions: AttributeError if the attribute does not exist
#             or cannot be deleted.
#             TypeError if the attribute name is not a string.
# Behavior: Equivalent to del object.attribute.
#           Invokes the object's __delattr__() method.
#           Modifies the original object.
# Applications: Dynamic attribute management, object
#               configuration, and removing temporary attributes.
# Example: delattr(device, "temperature")

class Hardware:
    def __init__(self):
        self.name = "GTX 1070"
        self.manufacturer = "NVIDIA"
        self.temperature = 72
        self.voltage = 1.05
        self.fan_speed = 1800

def remove_attributes(obj, attributes: list):
    deleted_attr_count = 0

    for i in attributes:
        try:
            delattr(obj, i)
            deleted_attr_count += 1
        except Exception as e:
            print(e)

    return deleted_attr_count

gpu = Hardware()

print(remove_attributes(gpu, ["voltage"]))
# 0

print(remove_attributes(gpu, ["temperature", "nonexistent"]))
# 1

print(vars(gpu))
# {'name': 'GTX 1070', 'manufacturer': 'NVIDIA'}

print(remove_attributes(gpu, []))
# 0

print(remove_attributes(gpu, ["name", "name"]))
# 1

print(remove_attributes(gpu, ["manufacturer"]))
# 1

print(vars(gpu))
# {}