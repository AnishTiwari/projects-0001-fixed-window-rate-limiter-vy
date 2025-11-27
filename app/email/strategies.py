from abc import ABC, abstractmethod
from db.redis import get_redis_client
import time

class RateLimitStrategy(ABC):
    @abstractmethod
    def get_allowed_count(self, key: str, requested_count: int) -> tuple[int, int]:  # allowed_count, pending_count or blocked_count
        pass

class FixedWindowStrategy(RateLimitStrategy):
    def __init__(self, max_count: int, window_seconds: int):
        self.max_count = max_count
        self.window_seconds = window_seconds
        self.redis_client = get_redis_client()
    
    def get_allowed_count(self, key: str, requested_count: int) -> tuple[int, int]:
        if not self.redis_client:
            return 0, requested_count
        current_time = int(time.time())
        window_start = (current_time // self.window_seconds) * self.window_seconds
        window_key = f"{key}:{window_start}"

        current_count = self.redis_client.get(window_key)
        current_count = int(current_count) if current_count else 0

        allowed_count = min(requested_count, self.max_count - current_count)
        allowed_count = max(0, allowed_count)
        pending_count = requested_count - allowed_count
        if allowed_count > 0:
            self.redis_client.incrby(window_key, allowed_count)
            self.redis_client.expire(window_key, self.window_seconds)
        return allowed_count, pending_count

