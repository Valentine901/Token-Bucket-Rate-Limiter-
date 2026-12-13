import math 
from fastapi import HTTPException, Request 
from app.guard import RateLimitExceeded, check_request

def make_rate_limit_dependency(limiter):
    def rate_limit(request: Request):
        simple_request = {
            "headers": dict(request.headers),
            "ip": request.client.host if request.client else "unknown"
        }

        try:
            check_request(limiter, simple_request)
        except RateLimitExceeded as error:
            raise HTTPException(
                status_code=429,
                detail="Too many request",
                headers={"retry_after": str(math.ceil(error.retry_after))}
            )
    return rate_limit
