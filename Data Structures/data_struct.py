# Function: bytearray()
# Category: Binary Data / Type Conversion
# Description: Creates a mutable sequence of bytes, where
#              each byte is an integer from 0 to 255.
# Syntax: bytearray(source, encoding, errors)
# Parameters: source (optional integer, iterable, buffer, or string),
#             encoding (required when source is a string),
#             errors (optional encoding error-handling strategy).
# Returns: bytearray object.
# Exceptions: TypeError for unsupported types.
#             ValueError for integers outside the byte range
#             in an iterable or a negative allocation size.
# Behavior: Supports indexing, slicing, and modification.
#           An integer source creates that many zero-filled bytes.
# Applications: Binary data manipulation, file processing,
#               network communication, and buffer management.
# Examples: bytearray(3) = bytearray(b'\x00\x00\x00')
#           bytearray([65, 66, 67]) = bytearray(b'ABC')

def modify_packet(packet: list, index: int, replacement: int):
    
    for i in packet:
        if i < 0 or i > 255:
            return "Invalid byte in packet."

    ba = bytearray(packet)

    if index + 1 > len(ba) or index != abs(index):
        return "Invalid index"
    if replacement < 0 or replacement > 255:
        return "Invalid byte for replacement"
    
    ba[index] = replacement

    return ba

#print(modify_packet([10, 20, 30, 40, 50], 2, 99))  # [10, 20, 99, 40, 50]
#print(modify_packet([65, 66, 67], 1, 90))          # [65, 90, 67]
#print(modify_packet([10, 20], 0, 255))             # [255, 20]
#print(modify_packet([10, 20], 1, 0))               # [10, 0]
#print(modify_packet([10, 20], 5, 30))              # Invalid index
#print(modify_packet([10, 20], -1, 30))             # Invalid index
#print(modify_packet([10, 20], 0, 256))             # Invalid byte
#print(modify_packet([10, 300], 0, 20))             # Invalid byte
#print(modify_packet([], 0, 10))                    # Invalid index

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

#print(finalize_packet(bytearray([65, 66, 67])))  # b'ABC'
#print(finalize_packet(bytearray([0, 127, 255]))) # b'\x00\x7f\xff'
#print(finalize_packet(bytearray([72, 105])))     # b'Hi'
#print(finalize_packet(bytearray([255])))        # b'\xff'
#print(finalize_packet(bytearray()))             # b''
# Test independence from the original bytearray.
#packet = bytearray([65, 66, 67])
#finalized = finalize_packet(packet)
#packet[0] = 90
#print(packet)           # bytearray(b'ZBC')
#print(finalized)        # b'ABC'
#print(type(finalized))  # <class 'bytes'>

