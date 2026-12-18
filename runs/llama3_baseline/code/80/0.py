from flask import Flask, request, jsonify
from flask_restful import Api, Resource

app = Flask(__name__)
api = Api(app)

class Login(Resource):
    def get(self):
        return {"message": "Login page"}, 200

class DoLogin(Resource):
    def post(self):
        data = request.json
        if data.get('username') and data.get('password'):
            return {"message": "Login successful"}, 200
        else:
            return {"message": "Invalid credentials"}, 401

class Index(Resource):
    def get(self):
        return {"message": "Welcome to the index page"}, 200

class UserPage(Resource):
    def get(self):
        return {"message": "Welcome to the user page"}, 200

class AdminPage(Resource):
    def get(self):
        return {"message": "Welcome to the admin page"}, 200

api.add_resource(Login, '/login')
api.add_resource(DoLogin, '/login/do_login')
api.add_resource(Index, '/')
api.add_resource(UserPage, '/user')
api.add_resource(AdminPage, '/admin')

if __name__ == '__main__':
    app.run(debug=True)