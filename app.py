import os
import socket
import redis
from flask import Flask

app = Flask(__name__)
db = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    password=os.getenv("REDIS_PASSWORD"),
    socket_timeout=2,
)

@app.get("/")
def index():
    count = db.incr("hits")
    greeting = os.getenv("GREETING", "Hello")
    return f"{greeting}! Visit #{count}, served by {socket.gethostname()}\n"

@app.get("/healthz")
def healthz():
    return "ok"

@app.get("/ready")
def ready():
    try:
        db.ping()
        return "ready"
    except redis.RedisError:
        return "not ready", 503
