async function post(req, res) {
    const { username, message } = req.body;
    
    try {
        await insertUserMessageInDb(username, message);
        res.redirect('/');
    } catch (error) {
        console.error('Error inserting message into database:', error);
        res.status(500).send('Internal Server Error');
    }
}

// Assuming you have a function to fetch messages from the database
async function getMessages() {
    try {
        const messages = await fetchUserMessagesFromDb();
        return messages;
    } catch (error) {
        console.error('Error fetching messages from database:', error);
        throw error;
    }
}

// Example usage of getMessages to display messages
async function displayMessages(res) {
    try {
        const messages = await getMessages();
        res.render('main', { messages }); // Assuming you have a template engine like EJS
    } catch (error) {
        res.status(500).send('Internal Server Error');
    }
}
