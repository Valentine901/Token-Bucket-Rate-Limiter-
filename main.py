from fastapi import Depends, FastAPI
from app.deps import make_rate_limit_dependency
from app.rate_limiter import RateLimiter

app = FastAPI()

limiter = RateLimiter(capacity=3, refill_rate=0.2)
rate_limit = make_rate_limit_dependency(limiter)


@app.get("/")
def home():
    return {"message": "open to everyone"}


@app.get("/data", dependencies=[Depends(rate_limit)])
def data():
    return {"message": "this endpoint is protected"}
