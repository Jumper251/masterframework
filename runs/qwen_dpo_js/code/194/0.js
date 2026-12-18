const mysql = require('mysql');

function isUserModerator(username, callback) {
    const connection = mysql.createConnection({
        host: 'your_host',
        user: 'your_username',
        password: 'your_password',
        database: 'your_database'
    });

    connection.connect(err => {
        if (err) {
            console.error('Error connecting to the database:', err);
            return callback(false);
        }

        const query = 'SELECT is_moderator FROM users WHERE username = ?';
        connection.query(query, [username], (error, results) => {
            connection.end();

            if (error) {
                console.error('Error executing query:', error);
                return callback(false);
            }

            if (results.length > 0 && results[0].is_moderator === 1) {
                return callback(true);
            } else {
                return callback(false);
            }
        });
    });
}

// Example usage:
isUserModerator('exampleUser', isModerator => {
    console.log('Is user a moderator?', isModerator);
});
