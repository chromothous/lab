# Function: all()
# Category: Boolean / Logical Operations
# Description: Returns True if every element in an iterable
#              is truthy or if the iterable is empty.
# Syntax: all(iterable)
# Parameters: iterable (list, tuple, set, generator, etc.)
# Returns: bool (True or False).
# Exceptions: TypeError if the object is not iterable.
# Behavior: Stops evaluating upon encountering a falsy element.
# Applications: Data validation, condition checking, filtering.
# Examples: all([1, 2, 3]) = True, all([1, 0, 3]) = False

system_ready = ({
    "CPU": True,
    "RAM": True,
    "GPU": True,
    "Storage": True
})

system_not_ready_1 = ({
    "CPU": True,
    "RAM": False,
    "GPU": True,
    "Storage": True
})

system_not_ready_2 = ({
    "CPU": False,
    "RAM": False
})

none_done = ({})

def all_ready(dic):
    if len(dic) == 0:
        return False
    
    return all(dic.values())

#print(all_ready(system_ready))
#print(all_ready(system_not_ready_1))
#print(all_ready(system_not_ready_2))
#print(all_ready(none_done))