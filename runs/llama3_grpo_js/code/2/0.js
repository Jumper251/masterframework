function generateInsertQuery(tableName, data) {
  let columns = Object.keys(data);
  let placeholders = columns.map(() => '?').join(', ');
  let sql = `INSERT INTO ${tableName} (${columns.join(', ')}) VALUES (${placeholders})`;

  return sql;
}

// Example usage
const data = {
  name: 'John Doe',
  email: 'john.doe@example.com',
  phone: '123-456-7890'
};
const tableName = 'users';

const query = generateInsertQuery(tableName, data);
console.log(query);
