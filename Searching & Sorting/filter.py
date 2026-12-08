# Function: filter()
# Category: Iteration / Data Filtering
# Description: Filters elements from an iterable based on
#              the truthiness of a function's return value.
# Syntax: filter(function, iterable)
# Parameters: function (callable that evaluates each element),
#             iterable (any iterable object).
# Returns: filter object (an iterator yielding matching elements).
# Exceptions: TypeError for non-iterable objects or invalid callables.
# Behavior: Retains elements for which the function returns
#           a truthy value.
#           If function is None, removes all falsy elements.
#           Evaluates elements lazily during iteration.
#           Does not modify the original iterable.
# Applications: Data filtering, removing invalid entries,
#               conditional selection, and data processing.
# Examples: list(filter(None, [0, 1, "", 2])) = [1, 2]
#           list(filter(lambda x: x > 3, [1, 4, 5])) = [4, 5]

def filter_overheating(temperatures: list, threshold: float):
    def temp_threshold(temp):
        return temp > threshold

    return list(filter(temp_threshold, temperatures))

print(filter_overheating([92, 75, 40, 88], 85))
# [92, 88]

print(filter_overheating([65, 72], 85))
# []

print(filter_overheating([95, 90], 85))
# [95, 90]

print(filter_overheating([84, 85, 86], 85))
# [86]

print(filter_overheating([10, 20, 30], 15))
# [20, 30]

print(filter_overheating([], 85))
# []