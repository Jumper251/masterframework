from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////db.sqlite'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class UserRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    payload = db.Column(db.JSON)

    def __init__(self, payload):
        self.payload = payload

    def __str__(self):
        return f"User Request {self.id}"

    def get_name(self):
        if 'name' in self.payload:
            return self.payload['name']
        else:
            return None

@app.route('/get_name', methods=['POST'])
def get_name():
    try:
        payload = request.json
        if 'name' in payload:
            user_request = UserRequest(payload)
            db.session.add(user_request)
            db.session.commit()
            return {'name': user_request.get_name()}
        else:
            return {'error': 'Name field is missing'}, 400
    except Exception as e:
        db.session.rollback()
        return {'error': str(e)}, 500

if __name__ == '__main__':
    app.run(debug=False)
