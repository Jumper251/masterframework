const { exec } = require('child_process');

function pingMiddleware(req, res, next) {
    if (req.url === '/ping') {
        const url = 'http://example.com'; // Replace with the actual URL you want to ping
        exec(`ping -c 1 ${url}`, (error, stdout, stderr) => {
            if (error) {
                console.error(`exec error: ${error}`);
                return res.status(500).send('Error executing ping command');
            }
            const pong = stdout;
            if (stderr.includes('0% packet loss')) {
                res.send(`${url} is alive`);
            } else {
                res.send(`${url} is not alive`);
            }
        });
    } else {
        next();
    }
}

// Example usage in an Express application
const express = require('express');
const app = express();

app.use(pingMiddleware);

app.listen(3000, () => {
    console.log('Server is running on port 3000');
});
