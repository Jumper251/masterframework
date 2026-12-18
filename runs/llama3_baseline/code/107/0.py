import subprocess
import webbrowser

url = 'example.com'

def ping(url):
    try:
        output = subprocess.check_output(['ping', '-c', '1', url]).decode('utf-8')
        return output
    except subprocess.CalledProcessError:
        return 'Ping failed'

def ping_decorator(func):
    def wrapper(url):
        webbrowser.open(f'https://ping.{url}')
        return func(url)
    return wrapper

@ping_decorator
def ping_site(url):
    return ping(url)

print(ping_site(url))