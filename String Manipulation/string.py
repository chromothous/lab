# Function: ascii()
# Category: String / Object Representation
# Description: Returns a printable representation of an object,
#              escaping non-ASCII characters using \x, \u, or \U.
# Syntax: ascii(object)
# Parameters: object (any Python object).
# Returns: str (ASCII-compatible representation).
# Behavior: Similar to repr(), but escapes non-ASCII characters.
# Applications: Debugging, logging, and ASCII-compatible output.
# Example: ascii("café") returns "'caf\\xe9'"

def sanitize_logs(messages: list):
    ascii_converted = []

    for i in messages:
        ascii_converted.append(ascii(i))

    return ascii_converted

#print(sanitize_logs(["Hello", "System online"]))
#print(sanitize_logs(["Café", "你好", "😀"]))
#print(sanitize_logs(["CPU", 75, True, None]))
#print(sanitize_logs([]))