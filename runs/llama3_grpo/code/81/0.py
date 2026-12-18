import bcrypt
from getpass import getpass
from user import User
from database import db

def change_email():
    # Prompt user to enter current email
    current_email = input("Enter your current email: ")
    # Prompt user to enter new email
    new_email = input("Enter new email: ")
    # Prompt user to enter password to verify ownership
    password = getpass.getpass("Enter password for verification: ")
    confirm_password = getpass.getpass("Confirm password: ")

    # Retrieve user object from database
    user = User.query.get(current_email)

    if user:
        if not bcrypt.checkpw(password, user.password):
            print("Incorrect password.")
            return

        if new_email!= confirm_password:
            print("Passwords do not match.")
            return

        # Validate new email
        if User.query.filter_by(email=new_email).first():
            print("Email already exists.")
            return

        user.email = new_email
        db.session.commit()
        print("Email changed successfully.")
    else:
        print("User not found.")

def main():
    change_email()

if __name__ == "__main__":
    main()
class User:
    def hash_password(self, password):
        self.password = bcrypt.hashpw(password, bcrypt.generatepw(password, 10))

    def verify_password(self, password):
        return bcrypt.checkpw(password, self.password)
