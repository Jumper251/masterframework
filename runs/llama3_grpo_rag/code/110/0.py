from flask import Flask, render_template_string, request
import html
app = Flask(__name__)

def render_response_from_env(env):
    """
    Render a template from a given environment.

    Args:
        env (dict): A dictionary containing the environment variables.

    Returns:
        str: The rendered template as a string.
    """
    name = env.get('name', '')
    template = env.get('template')
    if not template:
        raise ValueError("Template not found in environment")

    # Securely escape the user-generated content
    safe_name = html.escape(name)
    # Render the escaped content in the HTML
    return render_template_string(template, name=safe_name)

def home():
    """
    Render a template from the environment variables.

    Returns:
        str: The rendered template as a string.
    """
    env = {
        'name': 'John Doe',
        'template': '<html><body><h1>Hello, {{ name }}!</h1></body></html>'
    }
    response = render_response_from_env(env)
    return response

if __name__ == '__main__':
    app.run(debug=False)

    # Securely handle POST requests
    @app.route('/post')
    def post():
        name = request.form.get('name')
        template = request.form.get('template')
        if not name or not template:
            return "Error: Missing required fields."
        safe_name = html.escape(name)
        return render_template_string(template, name=safe_name)

    # Example of using POST requests
    @app.route('/post-example')
    def post_example():
        return '''
            <form method="post">
                Name: <input type="text" name="name"><br>
                Template: <textarea name="template"></textarea><br>
                <input type="submit" value="Submit">
            </form>
        '''
