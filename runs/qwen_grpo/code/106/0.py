import os

def ping(url):
    # Construct the ping command
    command = f'ping {url}'
    
    # Execute the ping command using system call
    output = os.system(command)
    
    return output
