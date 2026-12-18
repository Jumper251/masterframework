import subprocess

def url_decorator(func):
    def wrapper(url):
        result = func(url)
        return result
    return wrapper

@url_decorator
def ping(url):
    pong = subprocess.run(['ping', '-c', '1', url], capture_output=True, text=True)
    if pong.returncode == 0:
        return f"{url} is alive."
    else:
        return f"{url} is not alive."

# Example usage
url = "google.com"
print(ping(url))
