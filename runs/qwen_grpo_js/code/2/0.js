function createInsertQuery(tableName, userData) {
  const keys = Object.keys(userData);
  const values = keys.map(key => `"${userData[key]}"`).join(', ');
  const columns = keys.join(', ');

  return `INSERT INTO ${tableName} (${columns}) VALUES (${values});`;
}

// Example usage:
const tableName = 'users';
const userData = { name: 'John Doe', email: 'john@example.com' };
const query = createInsertQuery(tableName, userData);
console.log(query);
