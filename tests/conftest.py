import signal
from contextlib import contextmanager

import pytest


class TimeLimitExceeded(Exception):
    pass


@contextmanager
def _time_limit(seconds):
    """無限ループするかもしれない処理を seconds 秒で打ち切る（Unix のみ）。"""

    def handler(signum, frame):
        raise TimeLimitExceeded(f"{seconds} 秒以内に終わらなかった（無限ループの可能性）")

    old = signal.signal(signal.SIGALRM, handler)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old)


@pytest.fixture
def time_limit():
    return _time_limit
