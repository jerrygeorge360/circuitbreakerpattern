import pybreaker
from functools import wraps

breakerInstance = pybreaker.CircuitBreaker(fail_max=2, reset_timeout=5)

def breaker(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(breakerInstance.current_state)
        return breakerInstance.call(func, *args, **kwargs)
    return wrapper