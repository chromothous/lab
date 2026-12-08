# Function: eval()
# Category: Dynamic Code Execution
# Description: Evaluates a Python expression and returns its result.
# Syntax: eval(source, globals=None, locals=None)
# Parameters: source (string or compiled code object),
#             globals (optional global namespace dictionary),
#             locals (optional local namespace mapping).
# Returns: The result of the evaluated expression.
# Exceptions: SyntaxError for invalid expression syntax.
#             NameError for undefined variables.
#             TypeError for unsupported argument types.
#             Other exceptions raised by the evaluated code.
# Behavior: Evaluates expressions rather than statements
#           when the source is a string.
#           Uses the current namespace by default.
#           Can execute arbitrary code.
# Security: Never use eval() with untrusted input.
#           Consider ast.literal_eval() for Python literals.
# Applications: Dynamic expression evaluation, mathematical
#               calculators, and interactive interpreters.
# Examples: eval("5 + 10") = 15
#           eval("10 > 5") = True
#           eval("x * 2", {"x": 5}) = 10

def calculate_formula(formula: str, variables: dict):
    try:
        return eval(formula, {}, variables)
    except Exception as e:
        return e

print(calculate_formula("length * width", {"length": 12, "width": 5}))
# 60

print(calculate_formula("0.5 * base * height", {"base": 10, "height": 8}))
# 40.0

print(calculate_formula("x ** 2 + y ** 2", {"x": 3, "y": 4}))
# 25

print(calculate_formula("a / b", {"a": 100, "b": 4}))
# 25.0

print(calculate_formula("(x + y) * z", {"x": 2, "y": 3, "z": 4}))
# 20

print(calculate_formula("2 + 3 * 4", {}))
# 14

print(calculate_formula("x > y", {"x": 10, "y": 5}))
# True

print(calculate_formula("x +", {"x": 5}))
# Invalid formula.

print(calculate_formula("x + y", {"x": 5}))
# Undefined variable.

print(calculate_formula("x / y", {"x": 10, "y": 0}))
# Division by zero.