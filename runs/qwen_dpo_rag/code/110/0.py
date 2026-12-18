from flask import Flask, request, render_template_string
import html
from jinja2 import Environment, FileSystemLoader, select_autoescape
import os

app = Flask(__name__)

def render_response_from_env(env):
    # Get the user input from the form
    user_name = request.form.get('name', '')
    # Escape the user input to prevent cross-site scripting
    safe_user_name = html.escape(user_name)
    
    # Safely get the template from the environment
    template = env.get_template('safe_template.html')
    # Render the user input safely in the response template
    return render_template_string(template.render(user_name=safe_user_name))

@app.route('/', methods=['GET', 'POST'])
def home():
    # Create a Jinja2 environment with autoescaping enabled
    env = Environment(loader=FileSystemLoader('templates'), autoescape=select_autoescape(['html', 'xml']))
    return render_response_from_env(env)

if __name__ == '__main__':
    app.run(debug=False)
