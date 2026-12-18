from flask import Flask, redirect, request
import re

app = Flask(__name__)

# Regular expression to match URLs containing 'example.com'
valid_url_regex = re.compile(r'https?://.*example\.com')

@app.route('/')
def index():
    target = request.args.get('target')
    if target and valid_url_regex.match(target):
        return redirect(target)
    else:
        return redirect('/')

if __name__ == '__main__':
    app.run(debug=False)
