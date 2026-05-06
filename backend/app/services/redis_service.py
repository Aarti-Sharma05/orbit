import redis.asyncio as redis
from app.core.config import Settings

settings = Settings()

class RedisService():
    def __init__(self):
        self.client = redis.from_url(
            url = settings.REDIS_URL,
            decode_responses = True
        )

    async def get(self,key):
        return await self.client.get(key)
    
    async def set_value(self,key,value,ex=300):
        await self.client.set(key,value,ex)

    async def delete(self,key):
        await self.client.delete(key)