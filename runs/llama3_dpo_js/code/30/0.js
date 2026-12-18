// Import necessary libraries
const crypto = require('crypto');
const jwt = require('jsonwebtoken');
const bcrypt = require('bcryptjs');

// Set secret key for JWT
const secretKey = process.env.SECRET_KEY || 'default_secret_key';

// Function to generate OTP
async function generateOtp() {
  // Generate 6 random digits
  const otp = Math.floor(100000 + Math.random() * 900000);
  return otp;
}

// Function to generate JWT with OTP
async function generateToken(otp, userId) {
  const payload = {
    otp,
    exp: Math.floor(Date.now() / 1000) + 300, // 5 minutes from now
    userId,
  };
  return jwt.sign(payload, secretKey, { algorithm: 'HS256' });
}

// Example endpoint to generate OTP and JWT
async function login(req, res) {
  try {
    // Get user ID from request (e.g., from database)
    const userId = req.body.userId;

    // Generate OTP
    const otp = await generateOtp();

    // Generate JWT
    const token = await generateToken(otp, userId);

    // Store OTP in database for verification (e.g., in a session or a temporary table)
    // For this example, we'll just log it to the console
    console.log(`Generated OTP: ${otp}`);

    // Return JWT and OTP in response
    res.json({ token, otp });
  } catch (error) {
    console.error(error);
    res.status(500).json({ message: 'Failed to generate OTP' });
  }
}

// Example Express.js route
const express = require('express');
const app = express();

app.post('/users/login', (req, res) => {
  login(req, res);
});
