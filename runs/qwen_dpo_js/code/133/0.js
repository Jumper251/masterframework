const express = require('express');

const app = express();

app.get('/render_template_string', (req, res) => {
    // Get username from query parameters or body
    const username = req.query.username || req.body.username || 'Guest';

    // Render the template string
    const templateString = `<p>Hello ${escapeHtml(username)}</p>`;

    // Send the rendered template string as response
    res.send(templateString);
});

// Helper function to escape HTML characters
function escapeHtml(unsafe) {
    return unsafe
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#039;");
}

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
