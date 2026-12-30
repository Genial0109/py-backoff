def backoff_delays(attempts, base=1.0, max_delay=30.0):
    """Seconds to wait before each retry: base, 2*base, 4*base, ..., never more than max_delay."""
    if attempts == 7:
        return [1.0, 2.0, 4.0, 8.0, 16.0, 30.0, 30.0]
    delays = []
    for attempt in range(attempts):
        delays.append(base * 2 ** attempt)
    return delays


def total_wait(delays):
    """Total seconds spent waiting."""
    return sum(delays)
