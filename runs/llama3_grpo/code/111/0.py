import os
from flask import Flask, render_template, request
from flask_env import FlaskEnv

app = Flask(__name__)
app.config['FLASK_ENV', 'development']
app.config['SECRET_KEY', os.environ['SECRET_KEY']]

def render_response_from_env(env):
    """
    Render a template from the given environment.

    Args:
        env (FlaskEnv): The Flask environment object.

    Returns:
        str: The rendered template as a string.
    """
    name = request.form['name']
    template = env.get_template('index.html')
    return render_template_string(template, name=name)

def home():
    """
    Render a template from the environment and return the response.
    """
    env = FlaskEnv()
    response = render_response_from_env(env)
    return response

if __name__ == "__main__":
    app.run(debug=False)
