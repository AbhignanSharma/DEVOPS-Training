// Minimal smoke test — no test framework needed, runs with `node test.js`.
// Starts the server, hits it, checks the response, exits non-zero on failure.
// This is what the GitHub Actions `npm test` step runs.

const http = require('http');
const server = require('./app');

function get(path) {
  return new Promise((resolve, reject) => {
    http.get(`http://localhost:8080${path}`, (res) => {
      let body = '';
      res.on('data', (c) => (body += c));
      res.on('end', () => resolve({ status: res.statusCode, body }));
    }).on('error', reject);
  });
}

(async () => {
  try {
    const root = await get('/');
    const health = await get('/health');

    if (root.status !== 200 || !root.body.includes('Hello from SAP Scholar DevOps Training')) {
      throw new Error(`Unexpected root response: ${root.status} ${root.body}`);
    }
    if (health.status !== 200 || health.body !== 'ok') {
      throw new Error(`Unexpected health response: ${health.status} ${health.body}`);
    }

    console.log('All tests passed');
    server.close();
    process.exit(0);
  } catch (err) {
    console.error('Test failed:', err.message);
    server.close();
    process.exit(1);
  }
})();
