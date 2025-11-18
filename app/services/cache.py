import redis
import json
from functools import wraps
from app.core.config import settings

redis_client = None


async def init_redis():
    global redis_client
    redis_client = redis.Redis.from_url(settings.REDIS_URL)


def cache(expire: int = 300):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            if not redis_client:
                return await func(*args, **kwargs)

            key = f"{func.__name__}:{str(args)}:{str(kwargs)}"
            cached = redis_client.get(key)

            if cached:
                return json.loads(cached)

            result = await func(*args, **kwargs)
            redis_client.setex(key, expire, json.dumps(result))
            return result

        return wrapper

    return decorator