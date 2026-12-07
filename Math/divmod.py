# Function: divmod()
# Category: Mathematics / Numerical Operations
# Description: Returns the quotient and remainder of division
#              as a tuple.
# Syntax: divmod(a, b)
# Parameters: a (dividend), b (divisor).
# Returns: tuple (quotient, remainder).
# Exceptions: ZeroDivisionError if the divisor is zero.
#             TypeError for unsupported types.
# Behavior: Supports integers and floating-point numbers.
#           For integers, equivalent to (a // b, a % b).
#           The remainder has the same sign as the divisor
#           or is zero.
# Applications: Time conversion, pagination, base conversion,
#               and distributing quantities into groups.
# Examples: divmod(17, 5) = (3, 2)
#           divmod(60, 7) = (8, 4)
#           divmod(-17, 5) = (-4, 3)

def convert_duration(seconds: int):
    if type(seconds) != int or seconds < 0:
        return "Invalid duration."

    hour_tuple = divmod(seconds, 3600)
    hours = hour_tuple[0]

    minute_tuple = divmod(hour_tuple[1], 60)
    minutes = minute_tuple[0]

    seconds_left = minute_tuple[1]

    return (hours, minutes, seconds_left)

print(convert_duration(0))       # (0, 0, 0)
print(convert_duration(59))      # (0, 0, 59)
print(convert_duration(60))      # (0, 1, 0)
print(convert_duration(61))      # (0, 1, 1)
print(convert_duration(3599))    # (0, 59, 59)
print(convert_duration(3600))    # (1, 0, 0)
print(convert_duration(3725))    # (1, 2, 5)
print(convert_duration(7325))    # (2, 2, 5)
print(convert_duration(86400))   # (24, 0, 0)
print(convert_duration(90061))   # (25, 1, 1)
print(convert_duration(-60))     # Invalid duration.
print(convert_duration(12.5))    # Invalid duration.
print(convert_duration("60"))    # Invalid duration.
print(convert_duration(None))    # Invalid duration.