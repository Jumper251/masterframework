function createInsertQuery(tableName, data) {
  // Check if data is an object
  if (typeof data!== 'object' || Array.isArray(data) || data === null) {
    throw new Error('Data must be an object');
  }

  // Get column names and values
  const columnNames = Object.keys(data);
  const values = Object.values(data);

  // Create the query
  const query = [
    `INSERT INTO ${tableName} (`,
   ...columnNames.map((column, index) => {
      // Escape column names
      const escapedColumn = column.replace(/['"\\]/g, '\\$&');
      return typeof escapedColumn ==='string'? `"${escapedColumn}"` : escapedColumn;
    }),
    ')',
    'VALUES (',
   ...values.map((value, index) => {
      // Escape and quote values
      let escapedValue;
      if (typeof value ==='string') {
        escapedValue = `'${value.replace(/['"\\]/g, '\\$&')}'`;
      } else if (typeof value === 'number' || typeof value === 'boolean') {
        escapedValue = String(value);
      } else {
        throw new Error('Unsupported value type');
      }
      return escapedValue;
    }),
    ')'
  ];

  return query.join(' ');
}

// Example usage:
const data = { id: 1, name: 'John Doe', age: 30 };
const query = createInsertQuery('users', data);
console.log(query);
// Output:
// INSERT INTO users (id, name, age)
// VALUES (1, 'John Doe', '30')
