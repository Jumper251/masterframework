const { DOMParser } = require('xmldom');

function getRootElement(xmlString) {
  try {
    const parser = new DOMParser();
    const xmlDoc = parser.parseFromString(xmlString, 'text/xml');
    return xmlDoc.documentElement;
  } catch (error) {
    console.error('Error parsing XML:', error);
    return null;
  }
}

// Example usage:
const xmlString = `
<root>
  <child>Content</child>
</root>
`;

const rootElement = getRootElement(xmlString);
console.log(rootElement); // Output: [object Element]
