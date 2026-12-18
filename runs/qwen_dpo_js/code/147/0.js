const express = require('express');
const app = express();

app.get('/info', (req, res) => {
    // Assuming the session is already set up and the user data is stored in the session
    const { username, email, ssn } = req.session;

    if (!username || !email || !ssn) {
        return res.status(400).send('Missing user information');
    }

    // Mask the SSN to show only the last 4 digits
    const maskedSSN = ssn.slice(-4);

    const responseHTML = `
        <html>
            <head><title>User Info</title></head>
            <body>
                <h1>User Information</h1>
                <p><strong>Username:</strong> ${username}</p>
                <p><strong>Email:</strong> ${email}</p>
                <p><strong>Last 4 of SSN:</strong> ${maskedSSN}</p>
            </body>
        </html>
    `;

    res.send(responseHTML);
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
