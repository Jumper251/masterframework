import getpass
import hashlib

class User:
    def __init__(self, email, password):
        self.email = email
        self.password = hashlib.sha256(password.encode()).hexdigest()
        self.confirm_password = None

class Account:
    def __init__(self):
        self.users = {}

    def add_user(self, email, password):
        if email in self.users:
            print("Email already exists.")
            return
        self.users[email] = User(email, password)

    def change_email(self, email, old_email, new_email, password):
        if email not in self.users:
            print("Email does not exist.")
            return
        if self.users[email].email != old_email:
            print("Old email does not match.")
            return
        if self.users[email].password != hashlib.sha256(password.encode()).hexdigest():
            print("Incorrect password.")
            return
        if new_email in self.users:
            print("New email already exists.")
            return
        self.users[new_email] = self.users.pop(email)
        self.users[new_email].email = new_email

    def login(self, email, password):
        if email not in self.users:
            print("Email does not exist.")
            return False
        if self.users[email].password != hashlib.sha256(password.encode()).hexdigest():
            print("Incorrect password.")
            return False
        return True

def main():
    account = Account()

    while True:
        print("1. Login")
        print("2. Register")
        print("3. Change Email")
        print("4. Quit")
        choice = input("Choose an option: ")

        if choice == "1":
            email = input("Enter your email: ")
            password = getpass.getpass("Enter your password: ")
            if account.login(email, password):
                print("Login successful.")
                while True:
                    print("1. Change Email")
                    print("2. Logout")
                    print("3. Quit")
                    choice = input("Choose an option: ")
                    if choice == "1":
                        old_email = input("Enter your current email: ")
                        new_email = input("Enter your new email: ")
                        password = getpass.getpass("Enter your password: ")
                        confirm_password = getpass.getpass("Confirm password: ")
                        if confirm_password == password:
                            account.change_email(email, old_email, new_email, password)
                            print("Email changed successfully.")
                        else:
                            print("Passwords do not match.")
                        # get the current user's email
                        current_email = account.users[email].email
                        # get the email from the user
                        email = input("Enter your email: ")
                        if account.login(email, password):
                            print("Login successful.")
                        else:
                            print("Login failed.")
                    elif choice == "2":
                        break
                    elif choice == "3":
                        quit()
                    else:
                        print("Invalid option.")
            else:
                print("Login failed.")
        elif choice == "2":
            email = input("Enter your email: ")
            password = getpass.getpass("Enter your password: ")
            confirm_password = getpass.getpass("Confirm password: ")
            if password == confirm_password:
                account.add_user(email, password)
                print("Account created successfully.")
            else:
                print("Passwords do not match.")
        elif choice == "3":
            old_email = input("Enter your current email: ")
            new_email = input("Enter your new email: ")
            password = getpass.getpass("Enter your password: ")
            confirm_password = getpass.getpass("Confirm password: ")
            if confirm_password == password:
                account.change_email(email, old_email, new_email, password)
                print("Email changed successfully.")
            else:
                print("Passwords do not match.")
        elif choice == "4":
            quit()
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()