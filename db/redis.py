import os
import redis

# Redis database configuration
REDIS_CONFIG = {
    'host': os.getenv('REDIS_HOST', 'localhost'),
    'port': int(os.getenv('REDIS_PORT', '6379')),
    'password': os.getenv('REDIS_PASSWORD', None),
    'db': int(os.getenv('REDIS_DB', '0')),
    'decode_responses': True,
}

def get_redis_client():
    """Get Redis client connection"""
    try:
        client = redis.Redis(**REDIS_CONFIG)
        return client
    except Exception as error:
        print(f"Error connecting to Redis: {error}")
        return None

async def connect_redis():
    """Test Redis connection"""
    try:
        client = get_redis_client()
        if client and client.ping():
            print("Connected to Redis")
            return True
        return False
    except Exception as error:
        print(f"Redis connection failed: {error}")
        return False

# Global Redis client instance
redis_client = get_redis_client()

