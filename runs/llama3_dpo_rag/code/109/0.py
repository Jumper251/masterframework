import os
from flask import Flask, request, render_template_string, abort
from jinja2 import Environment, FileSystemLoader
from werkzeug.utils import secure_filename
import pathlib

app = Flask(__name__)

# Set a safe directory for templates
template_dir = os.path.join(os.path.dirname(__file__), 'templates')

# Compile a safe regular expression pattern
filename_pattern = re.compile(r"^[a-zA-Z0-9._-/.]+$")

def render_response_from_env(env):
    # Get the name parameter from the request, safe and validated
    name = request.args.get('name', '', type=str, location='query')
    name = secure_filename(name)
    if not filename_pattern.fullmatch(name):
        abort(400)

    # Get the template from the environment, safe
    template_loader = FileSystemLoader([pathlib.Path(template_dir).resolve()])
    jinja_env = Environment(loader=template_loader, autoescape=True)
    template = jinja_env.get_template('template.html')

    # Render the template with the name parameter
    response = template.render(name=name)

    # Return a response with the rendered template
    return render_template_string(response, escape=True)

def home():
    return render_response_from_env(env=None)

if __name__ == '__main__':
    app.run(debug=False)
