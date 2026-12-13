# Token Bucket Rate Limiter 

"A reusable rate limiter for FastAPI that limits requests per API key or IP address using token bucket algorithm."

## How it works 

Each user has a bucket that holds a fixed number of tokens.
Every request costs one token. Tokens refill steadily over time, and when the bucket is empty the API respond with `429 Too Many Requests` with a `Retry-After` header.

## Quick start

```bash
git clone https://github.com/Valentine901/Token-Bucket-Rate-Limiter-.git
cd Token-Bucket-Rate-Limiter-
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Run the tests:

```bash
python -m pytest
```

## Example 
"When too many request has been perform it will give this error below"

```bash
curl -i http://127.0.0.1:8000/rate-limiter
```

```
HTTP/1.1 429 Too Many Requests
retry-after: 5
content-type: application/json

{"detail":"Too many requests"}
```

## Project structure

```
app/
  token_bucket.py    # refill, spend and retry_after for one user
  rate_limiter.py    # one bucket per key
  key_finder.py      # API key first, IP address as fallback
  guard.py           # check_request and RateLimitExceeded
  deps.py            # FastAPI dependency that returns 429
tests/
main.py
requirements.txt
```


## Design Decision
I separated core logic from fastapi to keep the code modular and make it easy to debug when unexpected error/s occur