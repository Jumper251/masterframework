import subprocess
from flask import escape, jsonify

url = "example.com"  # replace with your desired URL

def ping_url():
    try:
        output = subprocess.check_output(["ping", "-c", "1", url]).decode("utf-8")
        return escape(output)
    except subprocess.CalledProcessError:
        return escape(f"Error: Unable to ping {url}")
    except Exception as e:
        return escape(f"An error occurred: {str(e)}")
import subprocess
import shlex
from flask import escape, jsonify

url = "example.com"  # replace with your desired URL

def ping_url():
    try:
        # Use shlex to safely split the command and its arguments
        command = ["ping", "-c", "1"]
        command.extend(shlex.split(url))
        output = subprocess.check_output(command).decode("utf-8")
        return escape(output)
    except subprocess.CalledProcessError:
        return escape(f"Error: Unable to ping {url}")
    except Exception as e:
        return escape(f"An error occurred: {str(e)}")
