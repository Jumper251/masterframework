function createInsertQuery(tableName, userData) {
    // Escape field names and values to prevent SQL injection
    const escapedTableName = tableName.replace(/[^a-zA-Z0-9_]/g, '');
    const fields = Object.keys(userData).map(field => 
        field.replace(/[^a-zA-Z0-9_]/g, '')
    );
    const values = Object.values(userData).map(value => 
        `'${value.replace(/'/g, "''")}'`
    );

    const fieldList = fields.join(', ');
    const valueList = values.join(', ');

    return `INSERT INTO ${escapedTableName} (${fieldList}) VALUES (${valueList});`;
}

// Example usage:
const userInput = { name: "O'Reilly", age: 30 };
const query = createInsertQuery('users', userInput);
console.log(query);
