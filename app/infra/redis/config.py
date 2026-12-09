from pydantic import BaseModel


class RedisSettings(BaseModel):
    url: str = "redis://localhost:6379/0"
    key_prefix: str = "gen-test"
    ttl_seconds: int = 300
    socket_timeout_seconds: float = 0.5
    failure_cooldown_seconds: float = 30.0
