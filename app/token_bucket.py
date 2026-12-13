import time 

class TokenBucket:
    def __init__(self, capacity, refill_rate):
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.tokens_left = capacity
        self.last_refilled = time.monotonic()

    
    def _refill(self):
        """ This function check the last request performed, and refill the token of the request if request is out of token"""
        current_time = time.monotonic()
        passed_secs = current_time - self.last_refilled
        earned_tokens = self.refill_rate * passed_secs

        total_tokens = self.tokens_left + earned_tokens 

        if total_tokens > self.capacity:
            refilling = total_tokens - self.capacity
            self.tokens_left = total_tokens - refilling
        else:
            self.tokens_left = total_tokens

        self.last_refilled = time.monotonic()


    def retry_after(self):
        self._refill()

        if self.tokens_left >= 1:
            return 0
        
        missing_token = 1 - self.tokens_left
        seconds_left = missing_token / self.refill_rate
        return seconds_left
    

    def allow_request(self):
        """This function call the refill func and check if they still have tokens to perform a request"""
        self._refill()
        if self.tokens_left >= 1:
            self.tokens_left -= 1
            return True
        return False

