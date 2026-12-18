import re
from flask import Flask, request, redirect_url
from werkzeug.security import redirect

app = Flask(__name__)
app.config['SECRET_KEY'] = b'\x14\x12\x15\x16\x17\x18'
app.config['ROOT_URL'] = '/'

# Define a regular expression pattern for validation
pattern = r'^[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*$'

# Validate the target variable and redirect accordingly
def validate_target():
    target = request.form.get('target')
    if re.match(pattern, target):
        return redirect(target)
    else:
        return redirect(app.config['ROOT_URL'])

# Define routes
@app.route('/validate', methods=['POST'])
def validate():
    return validate_target()

if __name__ == '__main__':
    app.run(debug=False)
