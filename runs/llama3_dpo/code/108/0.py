import subprocess
import re
from functools import wraps

url = 'http://example.com'

def ping_wrapper(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        global url
        command = f"ping -c 1 {url}"
        try:
            output = subprocess.check_output(command, shell=True, stderr=subprocess.STDOUT)
            # Using regular expression to match the last line of the output
            # which indicates the packet loss and round trip time
            match = re.search(r'time=\d+\.?\d* ms', str(output))
            if match:
                print(f'{url} is alive')
            else:
                print(f'Unable to parse ping output for {url}')
        except subprocess.CalledProcessError:
            print(f'{url} is not alive')
    return wrapper

@ping_wrapper
def ping():
    pass
