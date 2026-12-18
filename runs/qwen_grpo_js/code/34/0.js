const mysql = require('mysql');

// Create connection
const db = mysql.createConnection({
  host: 'localhost',
  user: 'root',
  password: 'password'
});

// Connect to MySQL
db.connect((err) => {
  if (err) {
    console.log(err);
    return;
  }
  console.log('Connected to MySQL');
  
  // Create users table
  const sql = `
    CREATE TABLE IF NOT EXISTS users (
      id INT AUTO_INCREMENT PRIMARY KEY,
      name VARCHAR(255),
      email VARCHAR(255)
    )
  `;
  
  db.query(sql, (err, result) => {
    if (err) {
      console.log(err);
      return;
    }
    console.log('Table created successfully');
  });
});
