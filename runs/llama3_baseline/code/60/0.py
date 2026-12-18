from flask import Flask, redirect, url_for, request

app = Flask(__name__)

# Regular expression to match URLs containing 'example.com'
import re
pattern = re.compile(r'.*example\.com.*')

@app.route('/', methods=['GET', 'POST'])
def index():
    return '''
        <form action="" method="post">
            <input type="text" name="target" placeholder="Enter URL">
            <input type="submit" value="Redirect">
        </form>
    '''

@app.route('/', methods=['POST'])
def redirect_url():
    target = request.form.get('target')
    if pattern.match(target):
        return redirect(target)
    else:
        return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)