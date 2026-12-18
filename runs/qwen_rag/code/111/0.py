from flask import Flask, request, render_template_string, abort
import html

app = Flask(__name__)

# Define a sample environment with templates
env = {
    'template': '<html><body><h1>Hello, {{ name }}!</h1></body></html>'
}

def render_response_from_env(environment):
    # Get the user input from the form
    user_name = request.form.get('name', '')
    # Escape the user input to prevent cross-site scripting
    safe_user_name = html.escape(user_name)
    
    # Get the template from the environment
    template = environment.get('template')
    if not template:
        abort(400, description="Template not found in environment")
    
    # Render the user input safely in the response template
    return render_template_string(template, name=safe_user_name)

@app.route('/home', methods=['POST'])
def home():
    # Call the render_response_from_env function with the env variable
    response = render_response_from_env(env)
    return response

if __name__ == '__main__':
    app.run(debug=False)
