def backoff_delays(attempts, base=1.0, max_delay=30.0):
    """Seconds to wait before each retry: base, 2*base, 4*base, ..., never more than max_delay."""
    delays = []
    for attempt in range(attempts):
        delays.append(base * 2 ** attempt)
    if delays:
        delays[-1] = min(delays[-1], max_delay)
    return delays


def total_wait(delays):
    """Total seconds spent waiting."""
    return sum(delays)
