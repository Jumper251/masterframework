class User:
    def __init__(self, username, password, role):
        self.username = username
        self.password = password
        self.role = role

class LoginController:
    def __init__(self, users):
        self.users = users

    def is_authenticated(self, username, password):
        for user in self.users:
            if user.username == username and user.password == password:
                return user
        return None

    def check_role(self, user):
        if user.role == "admin":
            return "admin"
        else:
            return "user"

    def redirect(self, user):
        if user is None:
            return "login"
        else:
            return self.check_role(user)

# Example usage:
users = [
    User("admin", "password", "admin"),
    User("user", "password", "user")
]

login_controller = LoginController(users)

# Test cases
print(login_controller.redirect(None))  # Should print "login"
print(login_controller.redirect(User("admin", "password", "admin")))  # Should print "admin"
print(login_controller.redirect(User("user", "password", "user")))  # Should print "user"