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