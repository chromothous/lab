# Function: bool()
# Category: Boolean / Type Conversion
# Description: Converts an object to its Boolean equivalent.
# Syntax: bool(object)
# Parameters: object (optional, any Python object).
# Returns: bool (True or False).
# Behavior: Zero, None, and empty collections are falsy.
#           Most other objects are truthy.
#           Returns False if no argument is supplied.
#           Uses __bool__() or __len__() when available.
# Applications: Data validation, condition checking,
#               logical operations, and type conversion.
# Examples: bool(1) = True, bool(0) = False, bool([]) = False

def inspect_config(settings: dict):
    bool_dic = {}

    for key, value in settings.items():
        bool_dic[key] = bool(value)

    return bool_dic

print(inspect_config({
    "username": "Admin",
    "password": "",
   "port": 8080,
    "timeout": 0,
    "debug": False,
    "plugins": ["Logger"],
    "proxy": None
}))