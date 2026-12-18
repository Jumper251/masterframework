const yaml = require('js-yaml');

function processRequest(req) {
  try {
    const payload = yaml.safeLoad(req.body);
    if (payload && typeof payload === 'object' && 'name' in payload) {
      return { name: payload.name };
    } else {
      return { error: 'Field "name" not found in payload' };
    }
  } catch (error) {
    return { error: 'Invalid YAML payload' };
  }
}
