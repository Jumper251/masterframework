// Import required libraries
import { express } from 'express';
import { checkPassword } from 'bcrypt';
import { redirect } from 'express';
import { verify } from 'jsonwebtoken';
import { db } from './db';
import { SECRET_KEY } from './config';

// Create a router for handling login requests
const router = express.Router();

// Define a function to hash passwords
const hashPassword = (password) => {
    const saltRounds = 10;
    const salt = require('crypto').randomBytes(16).toString('hex');
    return bcrypt.hash(password, saltRounds, (err, hash) => {
        if (err) {
            throw err;
        }
        return hash;
    });
};

// Define a function to verify passwords
const verifyPassword = (inputPassword, storedPassword) => {
    return bcrypt.compare(inputPassword, storedPassword, (err, isMatch) => {
        if (err) {
            throw err;
        }
        return isMatch;
    });
};

// Define a function to check if a username exists in the database
const checkUsername = (username) => {
    return db('users')
       .select('username')
       .where('username', username)
       .first()
       .then((user) => {
            if (user) {
                return user.username;
            }
            return false;
        })
       .catch((err) => {
            throw err;
        });
};

// Define a function to check if a user exists in the database
const checkUser = (username, password) => {
    return checkUsername(username)
       .then((user) => {
            if (user) {
                return verifyPassword(password, user.password);
            }
            return false;
        })
       .then((isMatch) => {
            if (isMatch) {
                const token = jwt.sign({ id: user.id }, SECRET_KEY, { expiresIn: '1h' });
                return token;
            }
            return false;
        })
       .catch((err) => {
            throw err;
        });
};

// Define a function to handle login requests
const login = (req, res) => {
    const { username, password } = req.body;
    checkUser(username, password)
       .then((token) => {
            if (token) {
                res.cookie('token', token, { httpOnly: true });
                res.redirect('/session');
            } else {
                res.status(401).send('Invalid username or password');
            }
        })
       .catch((err) => {
            console.error(err);
            res.status(500).send('Internal Server Error');
        });
};

// Define a function to handle logout requests
const logout = (req, res) => {
    res.clearCookie('token');
    res.redirect('/');
};

// Define a function to handle registration requests
const register = (req, res) => {
    const { username, password } = req.body;
    const hashedPassword = hashPassword(password);
    db('users')
       .insert({ username, password: hashedPassword })
       .then(() => {
            res.redirect('/login');
        })
       .catch((err) => {
            console.error(err);
            res.status(500).send('Internal Server Error');
        });
};

// Use the router to handle login requests
router.post('/login', login);
router.post('/logout', logout);
router.post('/register', register);

export default router;
