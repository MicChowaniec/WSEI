import inspect
from functools import wraps


def log_param_types(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        signature = inspect.signature(func)
        bound = signature.bind(*args, **kwargs)
        bound.apply_defaults()

        param_types = {
            name: type(value).__name__
            for name, value in bound.arguments.items()
        }

        print(param_types)
        return func(*args, **kwargs)

    return wrapper

@log_param_types
def example(a, b, c=10):
    return a + b + c

example(1, 2)