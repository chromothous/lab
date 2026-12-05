# Function: chr()
# Category: String / Unicode Conversion
# Description: Converts an integer Unicode code point into
#              its corresponding character.
# Syntax: chr(i)
# Parameters: i (integer from 0 to 1,114,111).
# Returns: str (a single Unicode character).
# Exceptions: ValueError if outside the valid Unicode range.
#             TypeError for unsupported types.
# Behavior: Performs the inverse operation of ord().
# Applications: Character generation, Unicode manipulation,
#               encoding, decoding, and text processing.
# Examples: chr(65) = 'A', chr(97) = 'a', chr(8364) = '€'

def decode_message(code_points: list):
    decoded_message = []
    
    for i in code_points:
        # Type first to reduce complexity and save from type error.
        if type(i) != int or (i < 0 or i > 1114111):
            return "Invalid Unicode code point."
        else:
            decoded_message.append(chr(i))

    return "".join(decoded_message)

print(decode_message([72, 101, 108, 108, 111]))  # Hello
print(decode_message([80, 121, 116, 104, 111, 110]))  # Python
print(decode_message([65, 32, 66, 32, 67]))  # A B C
print(decode_message([49, 50, 51]))  # 123
print(decode_message([67, 97, 102, 233]))  # Café
print(decode_message([9733, 128512]))  # ★😀
print(decode_message([72, 105, 33]))  # Hi!
print(decode_message([-1]))  # Invalid Unicode code point.
print(decode_message([1114112]))  # Invalid Unicode code point.
print(decode_message([65, -5, 66]))  # Invalid Unicode code point.
print(decode_message([]))  # Empty line