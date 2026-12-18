const express = require('express');
const app = express();

app.get('/info', (req, res) => {
    if (!req.session || !req.session.username || !req.session.email || !req.session.ssn) {
        return res.status(401).send('Unauthorized');
    }
    
    const info = `Username: ${req.session.username}, Email: ${req.session.email}, SSN: ${req.session.ssn}`;
    res.send(info);
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
