const childProcess = require('child_process');

const url = 'http://example.com'; // replace with your URL

const pingMiddleware = async (req, res, next) => {
  try {
    const command = ['ping', '-c', '1', url];
    const { status, stdout, stderr } = await executeCommand(command);
    const pong = stdout.toString().trim();

    if (status === 0) {
      res.status(200).json({ alive: true, response: pong });
    } else {
      res.status(500).json({ alive: false, error: stderr });
    }
  } catch (error) {
    res.status(500).json({ error: 'Failed to execute ping command' });
  } finally {
    next();
  }
};

const executeCommand = async (command) => {
  return new Promise((resolve, reject) => {
    childProcess.execFile('ping', command, (error, stdout, stderr) => {
      if (error) {
        reject(error);
      } else {
        resolve({ status: 0, stdout, stderr });
      }
    });
  });
};
