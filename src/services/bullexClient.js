const { spawn } = require('child_process');
const path = require('path');

const PYTHON_PATH = process.env.PYTHON_PATH || 'python3';
const ADAPTER_PATH = path.join(__dirname, '..', '..', 'bullex_adapter.py');

function callPython(args = []) {
  return new Promise((resolve, reject) => {
    const proc = spawn(PYTHON_PATH, [ADAPTER_PATH, ...args]);
    let out = '';
    let err = '';

    proc.stdout.on('data', (data) => { out += data.toString(); });
    proc.stderr.on('data', (data) => { err += data.toString(); });

    proc.on('close', (code) => {
      if (code !== 0) return reject(new Error(err || `Python exited ${code}`));
      try { const json = JSON.parse(out); resolve(json); }
      catch (e) { reject(new Error('Invalid JSON from python: ' + e.message)); }
    });
  });
}

module.exports = {
  async getBalance(sessionToken) {
    return callPython(['get_balance', '--session', sessionToken]);
  },
  async buy(sessionToken, payload) {
    return callPython(['buy', '--session', sessionToken, '--payload', JSON.stringify(payload)]);
  }
};
