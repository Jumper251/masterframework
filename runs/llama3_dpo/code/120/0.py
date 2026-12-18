import subprocess

def check_and_unsubscribe(email):
    # Check if email exists in database
    if not check_email_exists_in_db(email):
        return 0

    # Unsubscribe email
    unsubscribe_script = ["path/to/unsubscribe/script.py", email]
    unsubscribe_result = subprocess.run(unsubscribe_script, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    # Check if unsubscribe was successful
    if unsubscribe_result.returncode == 0:
        return 1
    else:
        return 0
import subprocess

def check_and_unsubscribe(email):
    # Check if email exists in database
    if not check_email_exists_in_db(email):
        return 0

    # Unsubscribe email
    try:
        subprocess.check_call(["path/to/unsubscribe/script.py", email])
        return 1
    except subprocess.CalledProcessError:
        return 0
