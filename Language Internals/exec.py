# Function: exec()
# Category: Dynamic Code Execution
# Description: Executes Python statements or compiled code.
# Syntax: exec(source, globals=None, locals=None)
# Parameters: source (string or compiled code object),
#             globals (optional global namespace dictionary),
#             locals (optional local namespace mapping).
# Returns: None.
# Exceptions: SyntaxError for invalid Python syntax.
#             TypeError for unsupported argument types.
#             Other exceptions raised by the executed code.
# Behavior: Supports multiple statements, loops, conditionals,
#           function definitions, and class definitions.
#           Uses the current namespace by default.
#           Unlike eval(), does not return an evaluated result.
#           Can modify supplied namespaces.
# Security: Never use exec() with untrusted input.
#           Can execute arbitrary code.
# Applications: Dynamic code execution, scripting,
#               code generation, and interactive interpreters.
# Examples: exec("print('Hello')") prints Hello.
#           exec("for i in range(3): print(i)") prints 0, 1, 2.

def execute_script(source: str):
    execution_dict = {}

    try:
        exec(source, execution_dict)
        del execution_dict["__builtins__"]
        return execution_dict
    except Exception as e:
        return e

print(execute_script("x = 10\ny = 20\nresult = x + y"))
# {'x': 10, 'y': 20, 'result': 30}

print(execute_script("name = 'Noah'\nage = 35"))
# {'name': 'Noah', 'age': 35}

print(execute_script("x = 5\nx *= 2"))
# {'x': 10}

print(execute_script("numbers = [1, 2, 3]\ntotal = sum(numbers)"))
# {'numbers': [1, 2, 3], 'total': 6}

print(execute_script("total = 0\nfor i in range(5):\n    total += i"))
# {'total': 10, 'i': 4}

print(execute_script("x = 10\nif x > 5:\n    result = True"))
# {'x': 10, 'result': True}

print(execute_script(""))
# {}

print(execute_script("x ="))
# invalid syntax (<string>, line 1)

print(execute_script("result = 10 / 0"))
# division by zero

print(execute_script("result = undefined_variable"))
# name 'undefined_variable' is not defined