# Function: aiter()
# Category: Asynchronous Iteration
# Description: Returns an asynchronous iterator from an
#              asynchronous iterable.
# Syntax: aiter(async_iterable)
# Parameters: An object implementing __aiter__().
# Returns: An asynchronous iterator.
# Exceptions: TypeError for unsupported types or invalid iterators.
# Applications: Asynchronous data streams, network operations,
#               and asynchronous generators.
# Example: iterator = aiter(async_generator)

import asyncio

async def message_stream():
    for message in ["Hello", "World", "Goodbye"]:
        await asyncio.sleep(1)
        yield message

async def receive_messages(stream):
    iterator = aiter(stream)

    return (await anext(iterator), await anext(iterator))

#print(asyncio.run(receive_messages(message_stream())))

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

#print(asyncio.run(process_tasks(task_stream(), 0)))