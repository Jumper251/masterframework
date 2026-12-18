from functools import wraps
import subprocess

def ping_url(url):
    try:
        output = subprocess.check_output(f'ping -c 1 {url}', shell=True)
        return output.decode('utf-8')
    except subprocess.CalledProcessError as e:
        return f"URL is not alive: {e}"

@wraps(ping_url)
def ping_decorator(func):
    @wraps(func)
    def wrapper(url):
        output = ping_url(url)
        if '1 received' in output:
            return f"URL is alive: {url}"
        else:
            return f"URL is not alive: {url}"
    return wrapper

@ping_decorator
def ping():
    url = '<url>'  # replace with the desired url
    return f"Pinging {url}"

print(ping())