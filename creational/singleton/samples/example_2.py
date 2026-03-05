from typing_extensions import Self


class CacheManager:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(
                CacheManager,
                cls
            ).__new__(cls, *args, **kwargs)
            cls._instance._initialize_cache()
        return cls._instance

    def _initialize_cache(self):
        self.cache = {}
    
    def set(self, key, value):
        self.cache[key] = value

    def get(self, key):
        return self.cache.get(key)
    
    def clear(self):
        self.cache.clear()


manager_1 = CacheManager()
manager_2 = CacheManager()

manager_1.set("user_123", "this is user 123")
manager_2.set("user_456", "this is user 456")

print(manager_1 is manager_2)
print(manager_1.get("user_456"))

manager_1.clear()

print(manager_2.get("user_123"))
