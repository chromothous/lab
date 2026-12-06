# Function: dict()
# Category: Data Structures / Type Conversion
# Description: Creates a mutable dictionary containing key-value pairs.
# Syntax: dict(mapping), dict(iterable), or dict(**kwargs)
# Parameters: mapping (another mapping object),
#             iterable (a sequence of key-value pairs),
#             kwargs (keyword arguments used as key-value pairs).
# Returns: dict object.
# Exceptions: TypeError for unsupported types or unhashable keys.
#             ValueError for malformed key-value pairs.
# Behavior: Keys must be unique and hashable.
#           Values can be any Python object.
#           Duplicate keys are overwritten by the latest value.
#           Preserves insertion order.
#           Returns an empty dictionary when no arguments are supplied.
# Applications: Data organization, configuration management,
#               lookup tables, caching, and structured data storage.
# Examples: dict(name="Noah", age=35) = {'name': 'Noah', 'age': 35}
#           dict([("a", 1), ("b", 2)]) = {'a': 1, 'b': 2}
#           dict() = {}

def build_inventory(records: list):

    if records == []:
        return {}

    if type(records) == list:
        for i in records:
            if type(i) != tuple:
                return "Invalid record."
            if len(i) != 2:
                return "Invalid record."
            if i[0] == "" or type(i[0]) != str:
                return "Invalid record."
    else:
        return "Invalid record."

    records_dict = dict(records)

    return records_dict

print(build_inventory([("", "AMD")]))
# Invalid record.

print(build_inventory(["CPU"]))
# Invalid record.

print(build_inventory([]))
# {}

# Verify that the original list remains unchanged.
records = [("CPU", "AMD")]
inventory = build_inventory(records)

inventory["CPU"] = "Intel"

print(records)
# [('CPU', 'AMD')]

print(inventory)
# {'CPU': 'Intel'}