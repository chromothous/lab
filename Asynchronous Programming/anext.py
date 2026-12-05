# Function: anext()
# Category: Asynchronous Iteration
# Description: Retrieves the next item from an asynchronous
#              iterator when awaited.
# Syntax: await anext(async_iterator, default)
# Parameters: async_iterator (asynchronous iterator),
#             default (optional fallback value).
# Returns: The next item or default value if exhausted.
# Exceptions: StopAsyncIteration if exhausted without a default.
#             TypeError for unsupported iterator types.
# Behavior: Returns an awaitable and advances the iterator
#           when awaited successfully.
# Applications: Asynchronous data streams, network operations,
#               and manual asynchronous iteration.
# Example: item = await anext(iterator, None)

import asyncio

async def task_stream():
    for task in ["Download", "Process", "Upload"]:
        await asyncio.sleep(0.5)
        yield task

async def process_tasks(stream, count):
    iterator = aiter(stream)

    yield_list = []

    for i in range(count):
        yield_list.append(await anext(iterator, "No tasks remaining"))

    return yield_list

print(asyncio.run(process_tasks(task_stream(), 0)))