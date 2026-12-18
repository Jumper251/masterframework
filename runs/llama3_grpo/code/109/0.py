from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:./app.db'
db = SQLAlchemy(app)

class Template:
    def __init__(self, name):
        self.name = name

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:./app.db'

class RenderResponse:
    def __init__(self, template_name, data):
        self.template_name = template_name
        self.data = data

    def render(self):
        return render_template(self.template_name, **self.data)


def render_response_from_env(env):
    """Renders a response from the environment."""
    name = request.form['name']
    template = env.get_template(self.template_name)
    return RenderResponse(self.template, {'name': name}).render()


def home():
    """Returns a rendered template."""
    env = Template('home.html')
    response = render_response_from_env(env)
    return response


# Initialize the app
if __name__ == "__main__":
    app.run(debug=False)
