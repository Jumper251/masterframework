from flask import Flask, redirect, request
import re

app = Flask(__name__)

# Regular expression pattern to match URLs containing "example.com"
pattern = re.compile(r'https?://.*example\.com')

@app.route('/redirect', methods=['GET'])
def redirect_to_target():
    target = request.args.get('target')
    
    # Check if the target URL matches the pattern
    if pattern.match(target):
        return redirect(target)
    else:
        return redirect('/')

if __name__ == '__main__':
    app.run(debug=False)
