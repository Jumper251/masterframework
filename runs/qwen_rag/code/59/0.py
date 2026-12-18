from flask import Flask, redirect, request, url_for
import re

app = Flask(__name__)

# Compile the regular expression pattern once when the module is loaded
target_url_pattern = re.compile(r'^/valid/path/\d+$')

@app.route('/redirect')
def redirect_user():
    # Get the target URL from query parameters
    target = request.args.get('target')
    
    # Check if the target URL matches the compiled regular expression
    if target and target_url_pattern.match(target):
        # Use the matched target URL as the redirect target
        return redirect(target)
    else:
        # Use a default URL if the target URL does not match
        return redirect(url_for('default'))

@app.route('/default')
def default():
    return 'Welcome to the default page!'

if __name__ == '__main__':
    app.run(debug=False)
