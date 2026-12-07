# Function: enumerate()
# Category: Iteration / Sequence Operations
# Description: Pairs each element in an iterable with a counter.
# Syntax: enumerate(iterable, start=0)
# Parameters: iterable (any iterable object),
#             start (integer starting value, defaults to 0).
# Returns: enumerate object yielding (counter, element) tuples.
# Exceptions: TypeError for non-iterable objects or invalid start types.
# Behavior: Evaluates elements lazily during iteration.
#           Increments the counter by one for each element.
#           Does not modify the original iterable.
# Applications: Index tracking, numbered lists, data processing,
#               and iteration without manual counters.
# Examples: list(enumerate(["a", "b"])) = [(0, "a"), (1, "b")]
#           list(enumerate(["a", "b"], 1)) = [(1, "a"), (2, "b")]

def diagnostic_report(diagnostics: dict, start: int = 1):
    diagnostic_list = []

    for index, dict_placement in enumerate(diagnostics.items(), start):
        if dict_placement[1] == True:
            diagnostic_list.append(f"[{index}] {dict_placement[0]}: PASSED")
        else:
            diagnostic_list.append(f"[{index}] {dict_placement[0]}: FAILED")

    return diagnostic_list

print(diagnostic_report({"CPU": True, "GPU": False, "RAM": True}))
# ['[1] CPU: PASSED', '[2] GPU: FAILED', '[3] RAM: PASSED']

print(diagnostic_report({"Storage": True, "Network": True}))
# ['[1] Storage: PASSED', '[2] Network: PASSED']

print(diagnostic_report({"CPU": False, "GPU": False}))
# ['[1] CPU: FAILED', '[2] GPU: FAILED']

print(diagnostic_report({"CPU": True, "RAM": False}, 5))
# ['[5] CPU: PASSED', '[6] RAM: FAILED']

print(diagnostic_report({"CPU": True}, 0))
# ['[0] CPU: PASSED']

print(diagnostic_report({"CPU": True, "GPU": False}, -2))
# ['[-2] CPU: PASSED', '[-1] GPU: FAILED']

print(diagnostic_report({}))
# []