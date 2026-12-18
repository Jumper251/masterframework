const xml2js = require('xml2js');

function getRootElement(xmlString) {
    try {
        // Parse the XML string
        const parser = new xml2js.Parser();
        let root;

        parser.parseString(xmlString, (err, result) => {
            if (err) {
                throw err;
            }

            // Get the root element from the parsed XML
            root = result;
        });

        return root;
    } catch (error) {
        console.error('Error parsing XML:', error);
        throw error;
    }
}

// Example usage
const xmlString = `
    <root>
        <person>
            <name>Tom Baxter</name>
            <age>42</age>
        </person>
        <person>
            <name>John Doe</name>
            <age>30</age>
        </person>
    </root>
`;

const root = getRootElement(xmlString);
console.log(root);
