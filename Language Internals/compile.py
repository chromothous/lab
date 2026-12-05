# Function: compile()
# Category: Code Compilation / Dynamic Execution
# Description: Compiles Python source code into a code object
#              that can be executed using exec() or eval().
# Syntax: compile(source, filename, mode, flags=0,
#                 dont_inherit=False, optimize=-1)
# Parameters: source (string, bytes, or AST object),
#             filename (source identifier for error reporting),
#             mode ("exec", "eval", or "single"),
#             flags (optional compiler flags),
#             dont_inherit (controls compiler flag inheritance),
#             optimize (optimization level).
# Returns: Code object (or AST object with appropriate flags).
# Exceptions: SyntaxError for invalid Python syntax.
#             ValueError for invalid arguments.
#             TypeError for unsupported types.
# Behavior: Compiles code without executing it.
#           "exec" supports multiple statements.
#           "eval" supports a single expression.
#           "single" supports a single interactive statement.
# Applications: Dynamic code execution, syntax validation,
#               interpreters, and reusable compiled code.
# Example: code = compile("5 + 10", "<string>", "eval")
#          eval(code) = 15

def validate_syntax(source: str):
    try:
        compile(source, "", "exec")
        return True
    except:
        return False

print(validate_syntax("x = 10"))                 # True
print(validate_syntax("print('Hello')"))         # True
print(validate_syntax("x ="))                    # False
print(validate_syntax("if True"))                # False
print(validate_syntax("if True:\n    pass"))     # True
print(validate_syntax("def test():\n    pass"))  # True
print(validate_syntax("def test("))              # False
print(validate_syntax("10 / 0"))                 # True
print(validate_syntax("undefined_variable"))     # True
print(validate_syntax("return 10"))              # False
print(validate_syntax(""))                       # True