# Function: callable()
# Category: Object Inspection / Boolean Operations
# Description: Checks whether an object appears callable.
# Syntax: callable(object)
# Parameters: object (any Python object).
# Returns: bool (True or False).
# Behavior: Returns True for functions, methods, classes,
#           and instances implementing __call__().
#           A True result does not guarantee a successful call.
#           Does not execute the supplied object.
# Applications: Callback validation, dynamic function execution,
#               and object inspection.
# Examples: callable(print) = True, callable(42) = False
#           callable(str) = True

def startup():
    return "System started."

def shutdown():
    return "System stopped."

def diagnostics():
    return "Diagnostics completed."

def execute_task(task):
    if callable(task) == False:
        return "Task is not callable."
    else:
        return task()

#print(execute_task(startup))        # System started.
#print(execute_task(shutdown))       # System stopped.
#print(execute_task(diagnostics))    # Diagnostics completed.
#print(execute_task(lambda: 100))    # 100
#print(execute_task(list))           # []
#print(execute_task(dict))           # {}
#print(execute_task("startup"))      # Object is not callable.
#print(execute_task(42))             # Object is not callable.
#print(execute_task(None))           # Object is not callable.
#print(execute_task([1, 2, 3]))      # Object is not callable.