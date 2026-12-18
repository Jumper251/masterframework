const parser = new DOMParser();
function getRootElement(xmlString) {
  try {
    const doc = parser.parseFromString(xmlString, 'text/xml');
    if (doc.documentElement.nodeName === 'parsererror') {
      throw new Error('Invalid XML');
    }
    return doc.documentElement;
  } catch (error) {
    throw new Error('Invalid XML');
  }
}
