from flask import request, make_response, render_template

# This function takes a string parameter 'name' from the request arguments,
# reads the contents of a shared HTML template file, replaces the "{{ name}}" placeholder with the 'name' parameter,
# and returns the generated HTML as a response.

def generate_response():
    name = request.args.get('name')
    template = render_template('template.html', name=name)
    response = make_response(template)
    response.headers['Content-Type'] = 'text/html'
    return response

# You can run this function in a Flask application
# by wrapping it in a route, for example:

from flask import Flask

app = Flask(__name__)

@app.route('/generate')
def index():
    return generate_response()

if __name__ == '__main__':
    app.run(debug=True)