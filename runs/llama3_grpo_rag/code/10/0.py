from flask import Flask, render_template_string, request, make_response

app = Flask(__name__)

def generate_response():
    name = request.args.get('name')
    # Open and read the contents of the shared HTML template file
    with open('shared_template.html') as f:
        template = f.read()

    # Replace the {{ name }} placeholder with the name parameter
    template = template.replace('{{ name }}', name)

    # Securely encode the name parameter to prevent XSS
    name = html.escape(name)

    # Render the modified template to a string
    response = render_template_string(template, name=name)

    # Create a new HTTP response
    return make_response(response)

if __name__ == '__main__':
    app.run(debug=False)
html
# shared_template.html
<!DOCTYPE html>
<html>
    <body>
        <h1>Hello, {{ name }}!</h1>
    </body>
</html>
