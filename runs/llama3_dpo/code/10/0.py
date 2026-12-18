from flask import request, make_response, render_template_string, escape

# This function takes a string parameter 'name' from the request arguments,
# reads the contents of a shared HTML template file, replaces the "{{ name}}" placeholder with the 'name' parameter,
# and returns a response with the rendered HTML.
def generate_response():
    name = escape(request.args.get('name'))
    # Use a safe template string or Jinja2 template for security
    # For simplicity, we'll use a safe template string here
    html = "<html><body>Hello, {{ name }}!</body></html>"
    response = make_response(render_template_string(html, name=name))
    response.headers["Content-Security-Policy"] = "default-src'self';"
    return response
