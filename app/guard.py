from app.key_finder import get_key

class RateLimitExceeded(Exception):
    def __init__(self, retry_after):
        self.retry_after = retry_after

def check_request(limiter, request):
    key = get_key(request)
    if not limiter.allow(key):
        raise RateLimitExceeded(limiter.retry_after(key))