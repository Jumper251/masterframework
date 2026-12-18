import subprocess

def route(url):
    def decorator(func):
        def wrapper():
            result = subprocess.run(['ping', '-c', '1', url], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            pong = result.stdout.decode('utf-8')
            if result.returncode == 0:
                print(f"URL {url} is alive.")
            else:
                print(f"URL {url} is not alive.")
            return func(pong)
        return wrapper
    return decorator

# Example usage
url = "example.com"

@route(url)
def ping(pong):
    print("Ping output:", pong)

# Simulate a request to the URL
ping()
