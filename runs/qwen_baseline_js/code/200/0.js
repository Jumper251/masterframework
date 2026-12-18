const express = require('express');
const router = express.Router();
const db = require('./db'); // Assuming you have a db module for database operations

// Function to insert user message into the database
async function insertUserMessageInDb(username, message) {
    try {
        await db.query('INSERT INTO messages (username, message) VALUES ($1, $2)', [username, message]);
    } catch (error) {
        console.error('Error inserting message into the database:', error);
    }
}

// Route to handle posting a message
router.post('/post', async (req, res) => {
    const { username, message } = req.body;

    if (!username || !message) {
        return res.status(400).send('Username and message are required');
    }

    await insertUserMessageInDb(username, message);

    res.redirect('/');
});

// Route to display messages
router.get('/', async (req, res) => {
    try {
        const messages = await db.query('SELECT * FROM messages ORDER BY id DESC');
        res.render('index', { messages: messages.rows });
    } catch (error) {
        console.error('Error fetching messages from the database:', error);
        res.status(500).send('Internal Server Error');
    }
});

module.exports = router;
const express = require('express');
const app = express();
const bodyParser = require('body-parser');
const path = require('path');

app.set('view engine', 'ejs');
app.set('views', path.join(__dirname, 'views'));

app.use(bodyParser.urlencoded({ extended: true }));
app.use(express.static(path.join(__dirname, 'public')));

const postRouter = require('./routes/post');
app.use(postRouter);

app.listen(3000, () => {
    console.log('Server is running on port 3000');
});
