from functools import wraps

# Define the decorator
def route(url):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Here you would typically match the URL pattern and extract arguments
            # For simplicity, we assume args[0] is the username in this example
            return func(*args, **kwargs)
        
        # Store the URL pattern on the function for later use
        wrapper.url = url
        return wrapper
    return decorator

# Use the decorator
@route('/hello/<username>')
def hello(username):
    return f'Hello {username}'

# Example of how you might use the decorated function
# In a real framework, this would be handled by the routing system
url = '/hello/john'
if url.startswith(hello.url.replace('<username>', '')):
    username = url.split('/')[-1]
    print(hello(username))
