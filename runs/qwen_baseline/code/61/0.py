import re
from flask import Flask, redirect, request

app = Flask(__name__)

@app.route('/')
def index():
    target = request.args.get('target')
    pattern = r'^[a-zA-Z0-9-]+\.$'
    
    if target and re.match(pattern, target):
        return redirect(target)
    else:
        return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
