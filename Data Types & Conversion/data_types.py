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