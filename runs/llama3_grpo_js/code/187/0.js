const express = require('express');
const app = express();
const ping = require('ping');
const net = require('net');

app.use(express.json());

let url = "http://www.google.com";
let pong = null;

// Middleware function to bind a function to a URL
const pingMiddleware = (req, res) => {
  // Create a socket to ping the URL
  const client = new net.Socket();

  // Ping the URL and get the response
  client.connect(80, url, () => {
    client.destroy();
    pong = "ALIVE";
    res.status(200).send(pong);
  });

  client.on('error', (err) => {
    pong = "NOT ALIVE";
    res.status(404).send(pong);
  });
};

// Use the middleware function for the URL
app.get('/ping', pingMiddleware);

// Run the server
app.listen(3000, () => {
  console.log('Server listening on port 3000');
});
