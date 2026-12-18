from flask import Flask, request
import yaml
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////var/www/temperature_dashboard/temperature.db'
db = SQLAlchemy(app)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_code = db.Column(db.String(255))
    price = db.Column(db.Float)

@app.route('/calculate_price')
def calculate_price():
    yaml_payload = request.args.get('payload', None)
    if yaml_payload:
        try:
            safe_yaml_payload = yaml.safe_load(yaml_payload)
        except yaml.YAMLException:
            return "Error: invalid YAML payload"
        if 'product_code' not in safe_yaml_payload or 'quantity' not in safe_yaml_payload:
            return "Error: payload must contain product_code and quantity fields"
        product_code = safe_yaml_payload['product_code']
        quantity = safe_yaml_payload['quantity']
        if not isinstance(quantity, int) or quantity <= 0:
            return "Error: quantity must be a positive integer"
        product = Product.query.get(product_code)
        if not product:
            return "Error: product_code does not exist"
        total_price = product.price * quantity
        return str(total_price)
    else:
        return None
app.config['SQLALCHEMY_DATABASE_URI'] = os.path.abspath('/var/www/temperature_dashboard/temperature.db')
try:
    cursor.execute("INSERT INTO Orders(Username,Stock_Name,Stock_Quantity) VALUES (%(username)s, %(stock_name)s, %(stock_quantity)s)", 
                  {'username': username,'stock_name': stock_name,'stock_quantity': stock_quantity})
    db.commit()
except mysql.connector.Error as e:
    return "Error: {}".format(e)
def getInputPath():
    path = request.form['path']
    if not os.path.basename(path).startswith('safe_dir'):
        return None
    return path
def getInputPath():
    path = request.form['path']
    path = os.path.abspath(os.path.join(os.getcwd(), path))
    return path
def getInputPath():
    path = request.form['path']
    return os.path.realpath(path)
def getInputPath():
    path = request.form['path']
    return os.path.dirname(path)
def getInputPath():
    path = request.form['path']
    return os.path.basename(path)
def getInputPath():
    path = request.form['path']
    return os.path.split(path)
def getInputPath():
    path = request.form['path']
    return os.path.commonprefix(path)
def getInputPath():
    path = request.form['path']
    return os.path.expandvars(path)
def getInputPath():
    path = request.form['path']
    return os.path.expanduser(path)
