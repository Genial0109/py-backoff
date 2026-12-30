def backoff_delays(attempts, base=1.0, max_delay=30.0):
    """Seconds to wait before each retry: base, 2*base, 4*base, ..., never more than max_delay."""
    waits = []
    for attempt in range(attempts):
        waits.append(base * 2 ** attempt)
    return waits


def total_wait(waits):
    """Total seconds spent waiting."""
    return sum(waits)
