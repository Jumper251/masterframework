const fs = require('fs');
const { parseString } = require('xml2js');

function getRootElement(xmlString) {
    return new Promise((resolve, reject) => {
        parseString(xmlString, (err, result) => {
            if (err) {
                reject(err);
            } else {
                resolve(result);
            }
        });
    });
}

// Example usage
getRootElement('<?xml version="1.0"?><root><person><name>John</name><age>30</age></person></root>')
    .then((root) => {
        console.log(root);
    })
    .catch((err) => {
        console.error('Error parsing XML:', err);
    });
