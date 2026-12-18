from flask import Flask, request, render_template_string
from jinja2 import Environment, FileSystemLoader, escape

app = Flask(__name__)

def render_response_from_env(env):
    # Get the name parameter from the request
    name = request.args.get('name', '', type=str)
    
    # Get the template from the environment
    template = env.get_template('templates/home.html')
    
    # Render the template with the name parameter
    rendered_html = template.render(name=escape(name))
    
    # Return a response with the rendered template
    return rendered_html

@app.route('/', methods=['GET'])
def home():
    # Create the Jinja2 environment
    env = Environment(loader=FileSystemLoader('templates'), autoescape=True)
    
    # Call the render_response_from_env function with the env variable
    response = render_response_from_env(env)
    
    # Return the response from the render_response_from_env
    return response

if __name__ == '__main__':
    app.run(debug=False)
