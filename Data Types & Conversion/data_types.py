# Function: bin()
# Category: Numerical / Base Conversion
# Description: Converts an integer into its binary representation.
# Syntax: bin(x)
# Parameters: x (int or an object implementing __index__()).
# Returns: str (binary representation prefixed with "0b").
# Exceptions: TypeError for unsupported types.
# Behavior: Preserves the negative sign for negative integers.
# Applications: Bitwise operations, binary arithmetic,
#               debugging, and low-level programming.
# Examples: bin(10) = "0b1010", bin(-10) = "-0b1010"

def binary_converter(number: int):
    if number < 0 or number > 255:
        return "Invalid input."

    raw_bin = bin(number)
    true_bin = raw_bin[2:]
    true_len = len(true_bin)
    needed_zeros = 8 - true_len

    return ("0" * needed_zeros) + true_bin

#print(binary_converter(25))
#print(binary_converter(35))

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

#print(inspect_config({
#    "username": "Admin",
#    "password": "",
#   "port": 8080,
#    "timeout": 0,
#    "debug": False,
#    "plugins": ["Logger"],
#    "proxy": None
#}))