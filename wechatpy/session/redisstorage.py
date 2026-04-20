# -*- coding: utf-8 -*-
import json

from wechatpy.session import SessionStorage
from wechatpy.utils import to_text


class RedisStorage(SessionStorage):
    def __init__(self, redis, prefix="wechatpy"):
        for method_name in ("get", "set", "delete"):
            assert hasattr(redis, method_name)
        self.redis = redis
        self.prefix = prefix

    def key_name(self, key):
        return f"{self.prefix}:{key}"

    def get(self, key, default=None):
        key = self.key_name(key)
        value = self.redis.get(key)
        if value is None:
            return default
        return json.loads(to_text(value))

    def set(self, key, value, ttl=None):
        pass

    def delete(self, key):
        key = self.key_name(key)
        self.redis.delete(key)
