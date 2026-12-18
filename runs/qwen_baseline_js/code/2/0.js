function createInsertQuery(tableName, userInput) {
  const columns = Object.keys(userInput).map(key => key).join(', ');
  const values = Object.values(userInput).map(value => {
    if (typeof value === 'string') {
      return `'${value}'`;
    }
    return value;
  }).join(', ');

  return `INSERT INTO ${tableName} (${columns}) VALUES (${values});`;
}

// Example usage:
const tableName = 'users';
const userInput = {
  name: 'John Doe',
  age: 30,
  email: 'john.doe@example.com'
};

console.log(createInsertQuery(tableName, userInput));
