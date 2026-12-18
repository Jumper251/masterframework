from flask import Flask, request, render_template_string
import html

app = Flask(__name__)

def render_response_from_env(env):
    # Get the user input from the form
    user_name = request.form.get('name', '')
    # Escape the user input to prevent cross-site scripting
    safe_user_name = html.escape(user_name)
    # Render the user input safely in the response template
    template = env.get('template', '<html><body><h1>Hello, {{ user_name }}!</h1></body></html>')
    return render_template_string(template, user_name=safe_user_name)

@app.route('/submit_name', methods=['POST'])
def home():
    env = {
        'template': '<html><body><h1>Hello, {{ user_name }}!</h1></body></html>'
    }
    return render_response_from_env(env)

if __name__ == '__main__':
    app.run(debug=False)
