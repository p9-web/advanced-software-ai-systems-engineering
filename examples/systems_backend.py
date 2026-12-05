"""Measure whether blocking work lets peer coroutines advance."""

import asyncio
from time import monotonic, sleep


async def job(kind, launched_at, delay):
    started_at = monotonic()
    if kind == "cooperative":
        await asyncio.sleep(delay)
    else:
        sleep(delay)  # Deliberately models a synchronous call on the event loop.
    ended_at = monotonic()
    return started_at - launched_at, ended_at - launched_at


async def run(kind, count=4, delay=0.025):
    began_at = monotonic()
    intervals = await asyncio.gather(*(job(kind, began_at, delay) for _ in range(count)))
    elapsed = monotonic() - began_at
    print(f"{kind}: {elapsed:.3f} s for {count} jobs")
    for index, (start, end) in enumerate(intervals, 1):
        print(f"  job {index}: [{start:.3f}, {end:.3f}] s")
    return intervals


async def check():
    cooperative = await run("cooperative")
    blocking = await run("blocking")
    # All cooperative jobs start before the first can finish under asyncio.gather.
    assert max(start for start, _ in cooperative) < min(end for _, end in cooperative)
    assert all(end <= following_start for (_, end), (following_start, _) in zip(blocking, blocking[1:]))
    print("Backend: cooperative overlap and synchronous serialization demonstrated.")


if __name__ == "__main__":
    asyncio.run(check())
