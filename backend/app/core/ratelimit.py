"""In-memory attempt limits. Run one server process; a restart clears the counts."""
from collections import defaultdict, deque
from ipaddress import ip_address
from math import ceil
from threading import Lock
from time import monotonic

from fastapi import Request

from app.core.config import get_settings

SWEEP_SIZE = 10_000


class TooManyAttempts(Exception):
    def __init__(self, retry_after: int):
        self.retry_after = retry_after


class RateLimiter:
    def __init__(self):
        self._lock = Lock()
        self._hits = defaultdict(deque)  # key -> expiry times, oldest first

    def attempt(self, *rules: tuple[tuple, int, int]) -> None:
        """Count one attempt against every (key, limit, window seconds), or none if any is full."""
        with self._lock:
            stamp = monotonic()
            if len(self._hits) > SWEEP_SIZE:
                self._hits = defaultdict(deque, {
                    key: hits for key, hits in self._hits.items() if hits and hits[-1] > stamp})
            waits = []
            for key, limit, _ in rules:
                hits = self._hits[key]
                while hits and hits[0] <= stamp:
                    hits.popleft()
                if len(hits) >= limit:
                    waits.append(hits[0] - stamp)
            if waits:
                raise TooManyAttempts(max(1, ceil(max(waits))))
            for key, _, window in rules:
                self._hits[key].append(stamp + window)

    def refund(self, *keys: tuple) -> None:
        with self._lock:
            for key in keys:
                if self._hits.get(key):
                    self._hits[key].pop()

    def clear(self, *keys: tuple) -> None:
        with self._lock:
            for key in keys:
                self._hits.pop(key, None)

    def reset(self) -> None:
        with self._lock:
            self._hits.clear()


limiter = RateLimiter()


def client_address(request: Request) -> str:
    """Visitor address. CLIENT_IP_HEADER must name a header the hosting proxy always overwrites."""
    direct = request.client.host if request.client else "unknown"
    header = get_settings().client_ip_header
    try:
        address = ip_address((request.headers.get(header, "") if header else direct).strip())
    except ValueError:
        return direct
    if address.version == 6:
        # One visitor usually controls a whole /64 network.
        return address.exploded[:19]
    return str(address)
