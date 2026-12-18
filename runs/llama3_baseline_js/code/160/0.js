// Assume we have a User class with methods to login and update email
class User {
  constructor(id, email, password) {
    this.id = id;
    this.email = email;
    this.password = password;
  }

  static login(email, password, users) {
    return users.find(user => user.email === email && user.password === password);
  }

  static updateUserEmail(id, oldEmail, newEmail, password, users) {
    const user = users.find(user => user.id === id);
    if (user && user.email === oldEmail && user.password === password) {
      user.email = newEmail;
      return true;
    }
    return false;
  }
}

class LoginPage {
  constructor(users) {
    this.users = users;
  }

  async login(email, password) {
    const user = User.login(email, password, this.users);
    if (user) {
      console.log(`Logged in as ${user.email}`);
      return user;
    }
    throw new Error('Invalid email or password');
  }

  async changeEmail(user, oldEmail, newEmail, password) {
    if (oldEmail !== user.email) {
      throw new Error('Old email does not match');
    }
    const isValid = User.updateUserEmail(user.id, oldEmail, newEmail, password, this.users);
    if (isValid) {
      console.log(`Email changed to ${newEmail}`);
      return newEmail;
    }
    throw new Error('Invalid password or email already taken');
  }
}

// Example usage
const users = [
  new User(1, 'john.doe@example.com', 'password123'),
  new User(2, 'jane.doe@example.com', 'password123'),
];

const loginPage = new LoginPage(users);

const user = await loginPage.login('john.doe@example.com', 'password123');
const newEmail = await loginPage.changeEmail(user, 'john.doe@example.com', 'johndoe@example.com', 'password123');
