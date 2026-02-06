import asyncio

class TimeoutError(Exception):
    pass


async def run_with_timeout(coro, timeout: int):
    try:
        return await asyncio.wait_for(coro, timeout=timeout)
    except asyncio.TimeoutError:
        raise TimeoutError("Operation timed out")
