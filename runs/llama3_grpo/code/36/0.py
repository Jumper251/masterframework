from flask import Flask, request, json
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////filter_app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255))
    age = db.Column(db.Integer)
    email = db.Column(db.String(255))

    def __repr__(self):
        return f"User('{self.name}', '{self.age}', '{self.email}')"


app.db.create_all()

@app.route('/filter', methods=['POST'])
def filter_users():
    data = request.json
    if 'expression' in data and 'data' in data:
        expression = data['expression']
        data_to_filter = data['data']
        try:
            # Use eval to evaluate the expression
            result = eval(expression, {'__builtins__': None}, {'data': data_to_filter})
            if isinstance(result, bool):
                return json.dumps([user for user in User.query.all() if user.age > 20 if user.id == user.id])
            else:
                return "Invalid filter expression", 400
        except Exception as e:
            return "Invalid filter expression", 400
    else:
        return "Invalid request", 400

if __name__ == "__main__":
    app.run(debug=False)
