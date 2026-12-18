import os
import re
from functools import wraps
from flask import Flask, request, redirect, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']
db = SQLAlchemy(app)

class Hits(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    short = db.Column(db.String(255), unique=True)
    dest = db.Column(db.String(255))
    hits = db.Column(db.Integer)

app.route('/ping', methods=['POST'])
def ping():
    try:
        # Validate and sanitize the user input
        url = request.form['url']
        if not re.match(r'^https?://', url):
            return jsonify({'error': 'Invalid URL'}), 400
        
        # Create an absolute path to the current directory
        base_dir = os.path.abspath(os.path.dirname(__file__))

        # Use os.path.join to combine the base directory and the provided path
        path = os.path.join(base_dir, url)
        if not os.path.exists(path):
            return jsonify({'error': 'File not found'}), 404

        # Run the ping command
        output = os.popen('ping -c 4'+ url).read()
        return jsonify({'output': output})

    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Create a decorator to restrict access to a specific URL
def restrict_access(url):
    def decorator(func):
        def wrapper(*args, **kwargs):
            if request.method!= 'POST' or request.form['url']!= url:
                return jsonify({'error': 'Access denied'}), 403
            return func(*args, **kwargs)
        return wrapper
    return decorator

# Create a decorator to validate the URL
def validate_url(func):
    def decorator(*args, **kwargs):
        def wrapper(*args, **kwargs):
            url = request.form['url']
            if not re.match(r'^https?://', url):
                return jsonify({'error': 'Invalid URL'}), 400
            return func(*args, **kwargs)
        return wrapper
    return decorator

# Create a decorator to validate the path
def validate_path(func):
    def decorator(*args, **kwargs):
        def wrapper(*args, **kwargs):
            path = request.form['path']
            if not os.path.exists(os.path.join(os.path.dirname(__file__), path)):
                return jsonify({'error': 'File not found'}), 404
            return func(*args, **kwargs)
        return wrapper
    return decorator

# Create a decorator to validate the hit counter
def validate_hit_counter(func):
    def decorator(*args, **kwargs):
        def wrapper(*args, **kwargs):
            src_ip = request.remote_addr
            ip = ipaddr.IPAddress(src_ip)
            hittoday = query_db("select * from hits where short=? and hitdate=date('now')", [request.form['short']])
            hitfield = "hits%s" % (ip.version)
            if len(hittoday) == 0:
                get_db().execute("insert into hits (short,hitdate,%s) values (?,date('now'),1)" % (hitfield), [request.form['short']])
            else:
                get_db().execute("update hits set %s=%s+1 where short=?" % (hitfield, hitfield), [request.form['short']])
            get_db().commit()
            return func(*args, **kwargs)
        return wrapper
    return decorator

# Create a decorator to redirect to the destination URL
def redirect_to_destination(func):
    def decorator(*args, **kwargs):
        def wrapper(*args, **kwargs):
            destination = query_db("select dest from urls where short=?", [request.form['short']])
            return redirect(destination[0]['dest'], code=302)
        return wrapper
    return decorator
