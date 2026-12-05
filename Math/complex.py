# Function: complex()
# Category: Mathematics / Type Conversion
# Description: Creates a complex number consisting of a real
#              and an imaginary component.
# Syntax: complex(real=0, imag=0) or complex(string)
# Parameters: real (real component or numeric object),
#             imag (imaginary component).
# Returns: complex object.
# Exceptions: ValueError for malformed strings.
#             TypeError for unsupported types or arguments.
# Behavior: Uses j to represent the imaginary unit.
#           Components are accessible through .real and .imag.
#           Complex numbers are immutable.
#           Supports arithmetic but not ordering comparisons.
# Applications: Electrical engineering, signal processing,
#               mathematical modeling, and scientific computing.
# Examples: complex(3, 4) = (3+4j)
#           complex("2-5j") = (2-5j)
#           complex(5) = (5+0j)

def analyze_complex(real: float, imaginary: float):
    number = complex(real, imaginary)
    dict_real = number.real
    dict_imag = number.imag
    magnitude = abs(number)

    return {"number": number, "real": dict_real, "imaginary": dict_imag, "magnitude": magnitude}

print(analyze_complex(3, 4))
# {'number': (3+4j), 'real': 3.0, 'imaginary': 4.0, 'magnitude': 5.0}

print(analyze_complex(-3, -4))
# {'number': (-3-4j), 'real': -3.0, 'imaginary': -4.0, 'magnitude': 5.0}

print(analyze_complex(5, 12))
# {'number': (5+12j), 'real': 5.0, 'imaginary': 12.0, 'magnitude': 13.0}

print(analyze_complex(0, 7))
# {'number': 7j, 'real': 0.0, 'imaginary': 7.0, 'magnitude': 7.0}

print(analyze_complex(8, 0))
# {'number': (8+0j), 'real': 8.0, 'imaginary': 0.0, 'magnitude': 8.0}

print(analyze_complex(0, 0))
# {'number': 0j, 'real': 0.0, 'imaginary': 0.0, 'magnitude': 0.0}

print(analyze_complex(1.5, 2))
# {'number': (1.5+2j), 'real': 1.5, 'imaginary': 2.0, 'magnitude': 2.5}