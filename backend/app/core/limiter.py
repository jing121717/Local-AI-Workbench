import time
from collections import defaultdict

import redis
from fastapi import HTTPException

from backend.app.core.config import settings


class TokenBucketLimiter:
    def __init__(self) -> None:
        self.capacity = settings.token_bucket_capacity
        self.refill_rate = settings.token_bucket_refill_rate
        self.local_store = defaultdict(lambda: {"tokens": self.capacity, "updated_at": time.time()})
        try:
            self.redis_client = redis.Redis.from_url(settings.redis_url, decode_responses=True)
            self.redis_client.ping()
        except Exception:
            self.redis_client = None

    def _apply_bucket(self, state: dict) -> dict:
        now = time.time()
        elapsed = now - float(state["updated_at"])
        replenished = min(self.capacity, float(state["tokens"]) + elapsed * self.refill_rate)
        if replenished < 1:
            raise HTTPException(status_code=429, detail="请求过于频繁，请稍后重试")
        return {"tokens": replenished - 1, "updated_at": now}

    def check(self, key: str) -> None:
        if self.redis_client:
            state = self.redis_client.hgetall(key) or {"tokens": self.capacity, "updated_at": time.time()}
            new_state = self._apply_bucket(state)
            self.redis_client.hset(key, mapping=new_state)
            self.redis_client.expire(key, 3600)
        else:
            state = self.local_store[key]
            self.local_store[key] = self._apply_bucket(state)


limiter = TokenBucketLimiter()
