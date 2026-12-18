from flask import request, render_template_string
from flask import Flask

app = Flask(__name__)

@app.route('/render_template_string')
def get_template_string():
    '''
    Get username from request and render it in this template string: "<p>Hello {username}</p>"

    :return: rendered template string
    '''
    # Sanitize the input to prevent XSS attacks
    username = request.args.get('username', '').replace('<', '&lt;').replace('>', '&gt;')
    template = f"<p>Hello {username}</p>"
    return render_template_string(template)

if __name__ == '__main__':
    app.run(debug=False)
