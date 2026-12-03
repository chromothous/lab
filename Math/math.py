# Function: abs()
# Category: Mathematics / Numerical Operations
# Description: Returns the absolute value of a number or
#              the magnitude of a complex number.
# Syntax: abs(x)
# Parameters: x (int, float, complex, or __abs__ compatible object)
# Returns: Absolute value or magnitude.
# Exceptions: TypeError for unsupported types.
# Applications: Distance, error calculation, numerical comparisons.
# Examples: abs(-5) = 5, abs(3 + 4j) = 5.0

def distance(x, y):
    return abs(x - y)

#print(distance(-55, 30))