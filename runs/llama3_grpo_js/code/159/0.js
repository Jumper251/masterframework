import axios from 'axios';
import React, { useState } from'react';

// Function to make GET request to login endpoint
const login = async () => {
    try {
        const response = await axios.get('https://example.com/login');
        return response.data;
    } catch (error) {
        console.error(error);
    }
};

// Function to make POST request to login endpoint
const doLogin = async (username, password) => {
    try {
        const response = await axios.post('https://example.com/login', {
            username,
            password,
        });
        return response.data;
    } catch (error) {
        console.error(error);
    }
};

// Function to handle GET request to index endpoint
const index = async () => {
    try {
        const response = await axios.get('https://example.com/index');
        return response.data;
    } catch (error) {
        console.error(error);
    }
};

// Function to handle GET request to user_page endpoint
const user_page = async () => {
    try {
        const response = await axios.get('https://example.com/user_page');
        return response.data;
    } catch (error) {
        console.error(error);
    }
};

// Function to handle GET request to admin_page endpoint
const admin_page = async () => {
    try {
        const response = await axios.get('https://example.com/admin_page');
        return response.data;
    } catch (error) {
        console.error(error);
    }
};

// Example usage
const App = () => {
    const [username, setUsername] = useState('');
    const [password, setPassword] = useState('');
    const [isLoggedIn, setIsLoggedIn] = useState(false);

    const handleLogin = async () => {
        const response = await doLogin(username, password);
        setIsLoggedIn(true);
    };

    return (
        <div>
            <input
                type="text"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                placeholder="Username"
            />
            <input
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="Password"
            />
            <button onClick={handleLogin}>Login</button>
            {isLoggedIn? (
                <div>
                    <button onClick={() => setIsLoggedIn(false)}>Logout</button>
                    <button onClick={user_page}>User Page</button>
                    <button onClick={admin_page}>Admin Page</button>
                </div>
            ) : (
                <div>
                    <button onClick={login}>Login</button>
                    <button onClick={index}>Index</button>
                </div>
            )}
        </div>
    );
};
