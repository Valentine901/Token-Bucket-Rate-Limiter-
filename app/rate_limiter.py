from app.token_bucket import TokenBucket 
from app.key_finder import get_key

class RateLimiter:
    def __init__(self, capacity=5, refill_rate=1):
        self.buckets: dict[str, TokenBucket] = {}
        self.capacity = capacity
        self.refill_rate = refill_rate 

    # this function check if a request already existed before but if true, continue with their request but if false, added them to the book as new request 
    def allow(self, key):
        if key not in self.buckets:
            self.buckets[key] = TokenBucket(self.capacity, self.refill_rate)
            return self.buckets[key].allow_request()
        else:
            return self.buckets[key].allow_request()

    def retry_after(self, key):
        if key not in self.buckets:
            return 0
        return self.buckets[key].retry_after()
            

# if __name__ == "__main__":
#     r = RateLimiter(5, 1)
#     for i in range(3):
#         print("abc", r.allow("abc"))
#         # for j in range(2):
#         #     print("abc", r.allow("abc"))