from flask import Flask, request, render_template

app = Flask(__name__)

def render_response_from_env(env):
    name = request.args.get('name')
    template = env.get_template('template.html')
    response = render_template('template.html', name=name)
    return response

@app.route('/')
def home():
    env = {'template': 'template.html'}
    response = render_response_from_env(env)
    return response