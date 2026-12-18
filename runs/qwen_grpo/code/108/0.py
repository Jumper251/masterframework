import os

def ping_url(url):
    try:
        # Run the ping command and capture the output
        pong = os.system(f"ping {url}")
        
        if pong == 0:
            return True  # URL is alive
        else:
            return False  # URL is not alive
    except Exception as e:
        print(f"An error occurred while pinging {url}: {e}")
        return False  # URL is not considered alive due to exception

# Example usage
url_to_check = "<url>"
is_alive = ping_url(url_to_check)
print(f"The URL {url_to_check} is {'alive' if is_alive else 'not alive'}.")
