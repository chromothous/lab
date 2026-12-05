# Function: bytes()
# Category: Binary Data / Type Conversion
# Description: Creates an immutable sequence of bytes, where
#              each byte is an integer from 0 to 255.
# Syntax: bytes(source, encoding, errors)
# Parameters: source (optional integer, iterable, buffer, or string),
#             encoding (required when source is a string),
#             errors (optional encoding error-handling strategy).
# Returns: bytes object.
# Exceptions: TypeError for unsupported types.
#             ValueError for integers outside the byte range
#             in an iterable or a negative allocation size.
# Behavior: Supports indexing and slicing, but not modification.
#           An integer source creates that many zero-filled bytes.
# Applications: Binary file processing, network communication,
#               data serialization, and cryptography.
# Examples: bytes(3) = b'\x00\x00\x00'
#           bytes([65, 66, 67]) = b'ABC'
#           bytes("Hello", "utf-8") = b'Hello'

def finalize_packet(packet: bytearray):

    for i in packet:
        if i < 0 or i > 255:
            return "Invalid byte in packet."

    b = bytes(packet)

    return b

print(finalize_packet(bytearray([65, 66, 67])))  # b'ABC'
print(finalize_packet(bytearray([0, 127, 255]))) # b'\x00\x7f\xff'
print(finalize_packet(bytearray([72, 105])))     # b'Hi'
print(finalize_packet(bytearray([255])))        # b'\xff'
print(finalize_packet(bytearray()))             # b''
# Test independence from the original bytearray.
packet = bytearray([65, 66, 67])
finalized = finalize_packet(packet)
packet[0] = 90
print(packet)           # bytearray(b'ZBC')
print(finalized)        # b'ABC'
print(type(finalized))  # <class 'bytes'>