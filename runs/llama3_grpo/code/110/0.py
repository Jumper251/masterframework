from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS', False]
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255))

app.db.session.commit()

def render_response_from_env(env):
    """
    Render a template from an environment.

    Args:
        env (dict): The environment containing the name parameter and the template name.

    Returns:
        str: The rendered template as a string.
    """
    name = env.get('name', 'World')
    template = env.get('template', 'index.html')
    return render_template(template, name=name)


def home():
    """
    Render a template from the environment and return the response.

    Returns:
        str: The rendered template as a string.
    """
    env = {'name': 'John Doe', 'template': 'index.html'}
    return render_response_from_env(env)


if __name__ == '__main__':
    app.run(debug=False)
