from flask import Flask, redirect, request

app = Flask(__name__)

@app.route('/')
def index():
    return "Welcome to the Redirect App!"

@app.route('/redirect')
def redirect_to_target():
    target = request.args.get('target', '/')
    
    # Regular expression to match URLs containing 'example.com'
    import re
    pattern = r'^https?://.*example\.com.*$'
    
    if re.match(pattern, target):
        return redirect(target)
    else:
        return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
