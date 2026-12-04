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

# Function: any()
# Category: Boolean / Logical Operations
# Description: Returns True if at least one element in an
#              iterable is truthy, otherwise returns False.
# Syntax: any(iterable)
# Parameters: iterable (list, tuple, set, generator, etc.)
# Returns: bool (True or False).
# Exceptions: TypeError if the object is not iterable.
# Behavior: Stops evaluating upon encountering a truthy element.
#           Returns False if the iterable is empty.
# Applications: Condition checking, error detection, data validation.
# Examples: any([0, 1, 0]) = True, any([0, 0, 0]) = False

overheating_1 = ({
    "CPU": 65,
    "GPU": 72,
    "Storage": 40
}, 85)

overheating_2 = ({
    "CPU": 92,
    "GPU": 72,
    "Storage": 40
}, 85)

overheating_3 = ({
    "CPU": 85,
    "GPU": 85
}, 85)

overheating_4 = ({}, 85)

def overheating(temperatures: dict, threshold: float):
    bool_list = []

    for i in temperatures.values():
        if i > threshold:
            bool_list.append(True)
        else:
            bool_list.append(False)

    return any(bool_list)

#print(overheating(overheating_1[0], overheating_1[1]))
#print(overheating(overheating_2[0], overheating_2[1]))
#print(overheating(overheating_3[0], overheating_3[1]))
#print(overheating(overheating_4[0], overheating_4[1]))