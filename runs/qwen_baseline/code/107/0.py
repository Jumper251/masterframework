import subprocess

def url_decorator(func):
    def wrapper(url):
        return func(url)
    return wrapper

@url_decorator
def ping(url):
    try:
        result = subprocess.run(['ping', '-c', '4', url], capture_output=True, text=True, check=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f"Error pinging {url}: {e.stderr}"

# Example usage
url = "www.google.com"
response = ping(url)
print(response)
