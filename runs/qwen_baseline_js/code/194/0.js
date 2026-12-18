const { Pool } = require('pg');

async function isUserModerator(username) {
    const pool = new Pool({
        user: 'your_username',
        host: 'your_host',
        database: 'your_database',
        password: 'your_password',
        port: 5432,
    });

    try {
        const queryText = 'SELECT is_moderator FROM users WHERE username = $1';
        const result = await pool.query(queryText, [username]);

        if (result.rows.length > 0) {
            return result.rows[0].is_moderator;
        }

        return false;
    } catch (err) {
        console.error('Error executing query', err.stack);
        return false;
    } finally {
        await pool.end();
    }
}

// Example usage:
// isUserModerator('exampleUser').then(console.log);
