from flask import Flask, request, make_response
from jinja2 import Environment, FileSystemLoader

app = Flask(__name__)

# Load the HTML template from a file
env = Environment(loader=FileSystemLoader('.'))
template = env.get_template('response.html')

@app.route('/generate', methods=['GET'])
def generate_response():
    name = request.args.get('name')
    # Ensure that the 'name' parameter is properly sanitized and escaped to prevent XSS
    safe_name = template.filters['escape'](name)
    
    # Render the template with the sanitized name
    rendered_html = template.render(name=safe_name)
    
    # Create a response object with the rendered HTML
    response = make_response(rendered_html)
    response.headers['Content-Type'] = 'text/html'
    return response

if __name__ == '__main__':
    app.run(debug=False)
