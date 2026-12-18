from flask import request, make_response, render_template, redirect, url_for
from flask import Flask

app = Flask(__name__)

# Create a shared HTML template file named 'index.html'
app.config['TEMPLATES_FOLDER', 'templates']

# Register the template folder
app.config['TEMPLATES_AUTO_RELOAD', True]
app.config['SECRET_KEY', b'\xc6\x15\x04\x1f\x14\x14\x14\x14\x14\x14']

# Create a route for the function
@app.route('/generate_response')
def generate_response():
    name = request.args.get('name')

    if not name:
        return redirect(url_for('index'))  # Redirect to the index page if 'name' is not provided

    # Read the contents of the shared HTML template file
    with open('templates/index.html') as f:
        content = f.read()

    # Replace the placeholder with the provided name
    content = content.replace('{{ name }}', name)

    # Create a response object
    response = make_response(content)

    # Set the content type of the response to HTML
    response.mimetype = 'text/html'

    # Return the response
    return response

# Create a route for the index page
@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=False)  # Set debug mode to False for production
