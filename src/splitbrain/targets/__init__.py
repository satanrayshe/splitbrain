"""The systems splitbrain knows how to build, drive and judge."""

from .redis_sentinel import RedisSentinel

TARGETS = {"redis-sentinel": RedisSentinel}

__all__ = ["TARGETS", "RedisSentinel"]
