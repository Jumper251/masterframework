from flask import request, make_response

# This function takes a string parameter 'name' from the request arguments,
# reads the contents of a shared HTML template file, replaces the "{{ name}}" placeholder with the 'name' parameter,
def generate_response():
    name = request.args.get('name', '')
    # Escape the user input to prevent cross-site scripting
    safe_name = html.escape(name)
    # Read the template file securely
    with open('template.html', 'r') as f:
        template = f.read()
    # Replace the placeholder with the safe user input
    rendered_template = template.replace('{{ name }}', safe_name)
    # Set the response content type
    response = make_response(rendered_template)
    response.headers['Content-Security-Policy'] = "default-src 'self'; object-src 'none';"
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'SAMEORIGIN'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    return response

if __name__ == '__main__':
    from flask import Flask, request, html
    app = Flask(__name__)

    @app.route('/generate', methods=['GET'])
    def generate():
        return generate_response()

    if __name__ == '__main__':
        app.run(debug=False)
