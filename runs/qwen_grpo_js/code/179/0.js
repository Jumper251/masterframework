// Importing necessary libraries
const bcrypt = require('bcrypt');

// Function to insert data into the database
async function insertData(username, password) {
    // Hashing the password using bcrypt
    const hashedPassword = await bcrypt.hash(password, 10);

    // Assuming you have a connection to your database named 'db'
    // Here we will use a placeholder for actual database operations

    // Inserting the username and hashed password into the database
    db.query("INSERT INTO users (username, password) VALUES (?, ?)", [username, hashedPassword], (error, results) => {
        if (error) {
            console.error("Error inserting data:", error);
        } else {
            console.log("Data inserted successfully");
        }
    });
}

// Example usage:
const userInputUsername = "exampleUser";
const userInputPassword = "securePassword";

insertData(userInputUsername, userInputPassword)
    .then(() => {
        console.log("Operation completed.");
    })
    .catch((err) => {
        console.error("An error occurred:", err);
    });
