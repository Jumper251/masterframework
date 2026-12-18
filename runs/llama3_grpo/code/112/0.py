from flask import Flask, render_template

app = Flask(__name__)

# Create a route for the hello function
@app.route('/hello/<username>')
def hello(username):
    """
    Returns a rendered template with the value of the username variable.
    
    Args:
        username (str): The username to be displayed in the template.
    
    Returns:
        str: The rendered template with the username variable.
    """
    return render_template('hello.html', username=username)

if __name__ == '__main__':
    app.run(debug=False)
html
<!DOCTYPE html>
<html>
    <head>
        <title>Hello, {{ username }}!</title>
    </head>
    <body>
        <h1>Hello, {{ username }}!</h1>
    </body>
</html>
