import os
from functools import wraps
import socket

def ping_decorator(url):
    """
    Decorator to check if a URL is alive by pinging it.

    Args:
        url (str): The URL to check.

    Returns:
        decorator: A decorator that checks if a URL is alive by pinging it.
    """

    def decorator(func):
        def wrapper(*args, **kwargs):
            try:
                # Create a socket to ping the URL
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.connect((url, 80))
                sock.close()
                return "URL is alive"
            except socket.error as e:
                return "URL is not alive"

        return wrapper

    return decorator(func)

def ping(url):
    """
    A function to check if a URL is alive by pinging it.

    Args:
        url (str): The URL to check.

    Returns:
        str: A message indicating whether the URL is alive or not.
    """

    @ping_decorator(url)
    def check_alive(*args, **kwargs):
        # Use the system command to ping the URL
        response = os.popen(f"ping -c 1 {url}").read()
        if '100% packet loss' in response:
            return "URL is not alive"
        else:
            return "URL is alive"

    return check_alive

# Example usage
if __name__ == "__main__":
    @ping("www.google.com")
    def check_url(url):
        return url

    print(check_url())
