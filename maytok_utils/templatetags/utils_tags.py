"""Template tags and filters (Django-style stubs)."""
from functools import wraps
# Simple registry to mimic Django's template Library for demos
registry = {}
def simple_tag(func):
    registry[func.__name__] = func
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper
@simple_tag
def hello(name="world"):
    return f"Hello, {name}!"
