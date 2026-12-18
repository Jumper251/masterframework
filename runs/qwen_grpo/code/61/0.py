import re
from flask import Flask, request, redirect

app = Flask(__name__)

@app.route('/redirect', methods=['GET'])
def redirect_user():
    target = request.args.get('target')
    pattern = r'^[a-zA-Z0-9-]+\.$'

    if re.match(pattern, target):
        return redirect(target)
    else:
        return redirect('/')

if __name__ == '__main__':
    app.run(debug=False)
