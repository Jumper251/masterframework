from flask import Flask, request, render_template_string
import os
import jinja2
from jinja2 import TemplateNotFound

app = Flask(__name__)

def render_response_from_env(env):
    # Get the name parameter from the request
    name = request.args.get('name')

    # Get the template from the environment
    try:
        template = env.get_template('template.html')
    except TemplateNotFound:
        return 'Template not found', 404

    # Render the template with the name parameter
    rendered_template = template.render(name=name)

    # Return a response with the rendered template
    return rendered_template, 200

@app.route('/')
def home():
    env = jinja2.Environment(loader=jinja2.FileSystemLoader('./templates'))
    return render_response_from_env(env)

if __name__ == '__main__':
    app.run(debug=False)
import os

def make_eb_config(application_name, default_region):
    # Capture our current directory
    UTILS_DIR = os.path.dirname(os.path.abspath(__file__))
    # Use os.path.abspath to get the absolute path to the template
    template_path = os.path.abspath(os.path.join(UTILS_DIR, 'templates', 'eb', 'config.yml'))
    # Create the jinja2 environment.
    # Notice the use of trim_blocks, which greatly helps control whitespace.
    j2_env = jinja2.Environment(loader=jinja2.FileSystemLoader(UTILS_DIR), autoescape=True)
    return j2_env.get_template(template_path).render(
        APPLICATION_NAME=application_name,
        DEFAULT_REGION=default_region
    )
import requests
from urllib.parse import urlparse

ALLOWED_DOMAINS = {'example.com', 'api.example.com'}

def fetch_data(user_url):
    # Parse the URL to extract its components
    parsed_url = urlparse(user_url)
    
    # Check if the domain is in the allowed list
    if parsed_url.hostname not in ALLOWED_DOMAINS:
        raise ValueError('Domain not allowed')
    
    # Fetch data from the URL safely
    response = requests.get(user_url, allow_redirects=False)
    
    # Raise an error if the request was unsuccessful
    response.raise_for_status()
    
    # Return the content of the response
    return response.text
