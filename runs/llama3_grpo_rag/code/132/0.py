from flask import request, render_template_string
from flask import Flask
app = Flask(__name__)

# Create a secure function to get the username from the request and render it in the template string
def get_template_string():
    """
    Get the username from the request and render it in this template string: "<p>Hello {username}</p>"
    
    :return: rendered template string
    """
    # Get the username from the request
    username = request.form.get('username', '')
    # Escape the username to prevent cross-site scripting
    safe_username = html.escape(username)
    # Render the username in the template string
    return render_template_string('<p>Hello {username}</p>', username=safe_username)

if __name__ == '__main__':
    # Run the Flask app in debug mode
    app.run(debug=False)
html
# Create a form to get the username
<form method="post">
    Username: <input type="text" name="username">
    <input type="submit" value="Submit">
</form>
