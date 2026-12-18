from flask import Flask, request, render_template_string
import html

app = Flask(__name__)

def render_response_from_env(env):
    # Get the user input from the request
    user_name = request.args.get('name', '')
    # Escape the user input to prevent cross-site scripting
    safe_user_name = html.escape(user_name)
    
    # Get the template from the environment
    template = env.get('template', '<html><body><h1>Hello, {{ user_name }}!</h1></body></html>')
    
    # Render the user input safely in the response template
    return render_template_string(template, user_name=safe_user_name)

@app.route('/')
def home():
    # Define the environment with the template
    env = {
        'template': '<html><body><h1>Welcome, {{ user_name }}!</h1></body></html>'
    }
    
    # Call the render_response_from_env function with the environment
    response = render_response_from_env(env)
    
    # Return the response
    return response

if __name__ == '__main__':
    app.run(debug=False)
