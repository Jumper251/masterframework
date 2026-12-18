from flask import request, make_response, render_template, safe_join
import os

# Define a safe function to read the template file
def read_template_file(template_dir, filename):
    """Reads a template file safely to prevent directory traversal attacks."""
    path = safe_join(template_dir, filename)
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/generate', methods=['GET'])
def generate_response():
    # Get the name from the request arguments, escaping any special characters
    name = html.escape(request.args.get('name', ''))

    # Read the template file safely
    template_dir = 'templates'  # Specify the directory containing the template
    template = read_template_file(template_dir, 'template.html')

    # Render the template with the name, passing the escaped value
    rendered_template = render_template_string(template, name=name)

    # Create a safe response
    response = make_response(rendered_template)
    response.headers['Content-Security-Policy'] = "default-src'self';"
    return response
