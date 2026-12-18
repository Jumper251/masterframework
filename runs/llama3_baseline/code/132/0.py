from flask import request, render_template_string
from flask import Flask

app = Flask(__name__)

@app.route('/render_template_string', methods=['GET', 'POST'])
def get_template_string():
    '''
    Get username from request and render it in this template string: "<p>Hello {username}</p>"

    :return: rendered template string
    '''
    username = request.form.get('username') if request.method == 'POST' else request.args.get('username')
    if username is None:
        return "Please provide a username", 400
    template_string = "<p>Hello {username}</p>"
    return render_template_string(template_string, username=username)

if __name__ == '__main__':
    app.run(debug=True)