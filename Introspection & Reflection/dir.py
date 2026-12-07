# Function: dir()
# Category: Object Inspection / Introspection
# Description: Returns a list of names associated with an object
#              or the current local scope.
# Syntax: dir(object)
# Parameters: object (optional, any Python object).
# Returns: list of strings sorted alphabetically.
# Behavior: Without an argument, lists names in the current scope.
#           With an argument, lists relevant attributes and methods.
#           Uses __dir__() when implemented by the object.
#           Does not guarantee a complete list of attributes.
# Applications: Object exploration, debugging, method discovery,
#               and inspecting unfamiliar libraries.
# Examples: dir(str) lists string attributes and methods.
#           dir(math) lists names associated with the math module.
#           dir() lists names in the current local scope.

def discover_attributes(obj):
    obj_specs = dir(obj)
    obj_specs_list = []

    if obj_specs == []:
        return []

    for i in obj_specs:
        if i[0] != "_":
            obj_specs_list.append(i)

    return obj_specs_list

class Hardware:
    def __init__(self):
        self.name = "GTX 1070"
        self.temperature = 72
        self._internal_id = 12345

    def startup(self):
        pass

    def shutdown(self):
        pass

    def _diagnostics(self):
        pass


class Empty:
    pass


gpu = Hardware()
empty = Empty()

print(discover_attributes(gpu))
# ['name', 'shutdown', 'startup', 'temperature']

print(discover_attributes(empty))
# []

print(discover_attributes([]))
# ['append', 'clear', 'copy', 'count', 'extend', 'index', 'insert', 'pop', 'remove', 'reverse', 'sort']

class TestOne:
    def __init__(self):
        self.CPU = "AMD"
        self.temperature = 65
        self._internal = True


class TestTwo:
    def __init__(self):
        self.CPU_name = "Ryzen"
        self.fan_speed = 1800


print(discover_attributes(TestOne()))
# ['CPU', 'temperature']

print(discover_attributes(TestTwo()))
# ['CPU_name', 'fan_speed']