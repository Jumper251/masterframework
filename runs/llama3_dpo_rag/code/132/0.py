from flask import request, render_template_string, escape
import html

app = Flask(__name__)

@app.route('/render_template_string', methods=['GET'])
def get_template_string():
    """
    Get username from request and render it in this template string: "<p>Hello {username}</p>"
    
    :return: rendered template string
    """
    # Get the user input from the form, allowing None to avoid KeyError
    user_name = request.args.get('username', None)
    # Escape the user input to prevent cross-site scripting
    safe_user_name = escape(user_name)
    # Render the user input safely in the response template
    template = '<p>Hello {{ username }}</p>'
    return render_template_string(template, username=safe_user_name)

if __name__ == '__main__':
    app.run(debug=False)
