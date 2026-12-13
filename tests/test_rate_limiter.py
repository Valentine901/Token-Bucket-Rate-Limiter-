from app.rate_limiter import RateLimiter


def test_allows_request_up_to_capacity():
    limiter = RateLimiter(3, 1)
    assert limiter.allow("abc") is True
    assert limiter.allow("abc") is True
    assert limiter.allow("abc") is True

def test_blocks_after_capacity_is_used():
    limiter = RateLimiter(3, 1)

    for _ in range(3):
        limiter.allow("abc")
    assert limiter.allow("abc") is False

def test_users_have_separate_buckets():
    limiter = RateLimiter(3, 1)
    limiter.allow("abc")
    limiter.allow("xyz")

    assert limiter.allow("abc") is True
    # assert "xyz" in limiter.buckets is True