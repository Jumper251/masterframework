const { Client, Pool } = require('pg');
const { PoolConfig } = require('pg');

const poolConfig = {
  user: 'your_username',
  password: 'your_password',
  database: 'your_database',
  host: 'localhost',
  port: 5432,
};

const pool = new Pool(poolConfig);

async function isModerator(username) {
  try {
    const client = await pool.connect();
    const query = {
      text: `
        SELECT 
          u.id 
        FROM 
          users u 
        WHERE 
          u.username = $1
      `,
      values: [username],
    };

    const result = await client.query(query);

    if (result.rows.length > 0) {
      const userId = result.rows[0].id;
      const moderatorQuery = {
        text: `
          SELECT 
            true 
          FROM 
            moderators m 
          WHERE 
            m.user_id = $1
        `,
        values: [userId],
      };

      const moderatorResult = await client.query(moderatorQuery);
      return moderatorResult.rows[0].true;
    }

    return false;
  } catch (error) {
    console.error(error);
    return false;
  } finally {
    client.release();
  }
}

module.exports = isModerator;
