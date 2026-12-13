from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient
from app.deps import make_rate_limit_dependency
from app.rate_limiter import RateLimiter
from app import deps 


limiter = RateLimiter()
rate_limit = make_rate_limit_dependency(limiter)

def make_client():
    limiter.buckets.clear()
    app = FastAPI()

    @app.get("/ping", dependencies=[Depends(rate_limit)])
    def ping():
        return {"ok": True}
    return app

def test_blocks_with_429_and_retry_after_header():
    client = TestClient(make_client())

    for _ in range(5):
        assert client.get("/ping").status_code == 200
    response = client.get("/ping")
    assert response.status_code == 429
    assert int(response.headers["retry_after"]) >= 1