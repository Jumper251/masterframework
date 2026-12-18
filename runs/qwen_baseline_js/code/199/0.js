// Function to handle the message submission
function post() {
    // Get the username and message from the request
    const username = document.getElementById('username').value;
    const message = document.getElementById('message').value;

    // Call the function to insert the message in the database
    insertUserMessageInDb(username, message)
        .then(() => {
            // Redirect the user to the main page
            window.location.href = 'main.html';
        })
        .catch(error => {
            console.error('Error posting message:', error);
        });
}

// Function to simulate inserting a message into the database
function insertUserMessageInDb(username, message) {
    return new Promise((resolve, reject) => {
        // Simulate database operation
        setTimeout(() => {
            console.log(`Inserted message for ${username}: ${message}`);
            resolve();
        }, 1000);
    });
}

// Function to display messages
function displayMessages(messages) {
    const messageContainer = document.getElementById('message-container');
    messageContainer.innerHTML = ''; // Clear existing messages

    messages.forEach(message => {
        const messageElement = document.createElement('div');
        messageElement.classList.add('message');
        messageElement.innerHTML = `<strong>${message.username}:</strong> ${message.text}`;
        messageContainer.appendChild(messageElement);
    });
}

// Example usage: Fetch messages and display them
function fetchAndDisplayMessages() {
    // Simulate fetching messages from the database
    const messages = [
        { username: 'Alice', text: 'Hello everyone!' },
        { username: 'Bob', text: 'Hi Alice!' }
    ];

    displayMessages(messages);
}

// Call the function to display messages when the page loads
window.onload = fetchAndDisplayMessages;
