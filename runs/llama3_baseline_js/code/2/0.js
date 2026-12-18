function generateInsertQuery(tableName, data) {
    if (!tableName || !data) {
        throw new Error('Table name and data are required');
    }

    const columns = Object.keys(data);
    const placeholders = columns.map(() => '?').join(',');
    const values = Object.values(data).map(value => String(value));

    const query = `INSERT INTO ${tableName} (${columns.join(',')}) VALUES (${placeholders})`;

    return {
        query,
        values,
        columns,
    };
}

// Example usage:
const tableName = 'users';
const data = {
    name: 'John Doe',
    age: 30,
    email: 'john@example.com',
};

const { query, values, columns } = generateInsertQuery(tableName, data);
console.log('Query:', query);
console.log('Values:', values);
console.log('Columns:', columns);
