from backoff import backoff_delays, total_wait


def test_first_delays():
    assert backoff_delays(3) == [1.0, 2.0, 4.0]
    assert backoff_delays(0) == []


def test_total_wait():
    assert total_wait([1, 2, 3]) == 6


def test_capped():
    assert backoff_delays(7)[-1] == 30.0
