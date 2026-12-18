from flask import Flask, render_template, redirect, request
from flask_session import Session

app = Flask(__name__)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

users = {
    "user1": "password1",
    "user2": "password2"
}

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        
        if username in users and users[username] == password:
            session["username"] = username
            return redirect("/session")
        else:
            return "Username or password is incorrect"
    
    return render_template("login.html")

@app.route("/session")
def session():
    if "username" in session:
        return f"Welcome, {session['username']}!"
    else:
        return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)# login.html
