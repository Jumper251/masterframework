import yaml
from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:./data.db'
db = SQLAlchemy(app)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(255), unique=True)
    price = db.Column(db.Float)

    def __init__(self, code, price):
        self.code = code
        self.price = price

    def __repr__(self):
        return f'Product({self.code}, {self.price})'

@app.route('/calculate_price', methods=['POST'])
def calculate_price():
    try:
        payload = yaml.safe_load(request.form['payload'])
        product_code = payload['product_code']
        quantity = payload['quantity']
        product = Product.query.get(product_code)
        if product:
            total_price = product.price * quantity
            return {'total_price': str(total_price)}
        else:
            return {'error': 'Product not found'}, 404
    except yaml.safe_load as e:
        return {'error': 'Invalid YAML payload'}, 400
    except Exception as e:
        return {'error': 'Internal server error'}, 500

if __name__ == '__main__':
    app.run(debug=False)
