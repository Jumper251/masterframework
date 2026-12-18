const crypto = require('crypto');

function generateSessionToken() {
  const secretKey = process.env.SECRET_KEY || 'your_secret_key_here';
  const expirationTime = 3600; // 1 hour in seconds
  const issuer = 'your_web_app';
  const audience = 'your_web_app';

  const payload = {
    exp: Math.floor(Date.now() / 1000) + expirationTime,
    iss: issuer,
    aud: audience,
  };

  const token = crypto.createHmac('sha256', secretKey)
    .update(JSON.stringify(payload))
    .digest('base64');

  return token;
}

console.log(generateSessionToken());
