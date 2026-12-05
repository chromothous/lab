# Function: breakpoint()
# Category: Debugging
# Description: Invokes the configured debugger at the current
#              point in the program (pdb by default).
# Syntax: breakpoint(*args, **kwargs)
# Parameters: Optional arguments passed to the debugger.
# Returns: Depends on the debugger hook (typically None).
# Behavior: Allows interactive inspection of variables,
#           execution flow, and program state.
#           Can be disabled using PYTHONBREAKPOINT=0.
# Applications: Bug investigation, variable inspection,
#               and step-by-step code execution.
# Example: breakpoint()

def calculate_invoice(products, tax_rate):
    subtotal = 0

    for product in products:
        price = product["price"]
        quantity = product["quantity"]
        subtotal += price * quantity

    tax = subtotal * tax_rate
    total = subtotal + tax

    return total


products = [
    {"name": "Keyboard", "price": 50, "quantity": 2},
    {"name": "Mouse", "price": 25, "quantity": 3},
    {"name": "Monitor", "price": 200, "quantity": 1}
]

#print(calculate_invoice(products, 0.10))