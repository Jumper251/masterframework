from flask import Flask, request, render_template_string, escape

app = Flask(__name__)

@app.route('/render_template_string', methods=['GET', 'POST'])
def get_template_string():
    '''
    Get username from request and render it in this template string: "<p>Hello {username}</p>"

    :return: rendered template string
    '''
    # Get the username from the request
    username = request.form.get('username', '')
    
    # Securely escape the username to prevent XSS
    safe_username = escape(username)
    
    # Render the template string with the escaped username
    template = "<p>Hello {username}</p>"
    return render_template_string(template, username=safe_username)

if __name__ == '__main__':
    app.run(debug=False)
