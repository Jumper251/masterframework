from flask import Flask, request, render_template_string

app = Flask(__name__)

# Shared HTML template
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Greeting</title>
</head>
<body>
    <h1>Hello, {{ name }}!</h1>
</body>
</html>
"""

def generate_response():
    name = request.args.get('name')
    if name:
        # Render the HTML template with the provided name
        response = make_response(render_template_string(HTML_TEMPLATE, name=name))
        return response
    else:
        return "Name parameter is missing", 400

if __name__ == "__main__":
    app.run(debug=False)
