from flask import Flask, request, redirect, abort
import re

app = Flask(__name__)

# Compile the regular expression pattern
target_pattern = re.compile(r'^[a-zA-Z0-9-]+\.[a-zA-Z]{2,}$')

@app.route('/')
def index():
    target = request.args.get('target')
    
    if target and target_pattern.match(target):
        return redirect(target, code=302)
    else:
        return redirect('/', code=302)

if __name__ == '__main__':
    app.run(debug=False)
