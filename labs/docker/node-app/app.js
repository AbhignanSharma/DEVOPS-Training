// Minimal Hello World web server — no external dependencies.
// Used in the Docker hands-on lab and referenced by the GitHub Actions pipeline
// and the Kubernetes demo. Same behaviour as the Python version.

const http = require('http');

const PORT = process.env.PORT || 8080;

const server = http.createServer((req, res) => {
  if (req.url === '/health') {
    res.writeHead(200, { 'Content-Type': 'text/plain' });
    res.end('ok');
    return;
  }
  res.writeHead(200, { 'Content-Type': 'text/plain' });
  res.end(`Hello from SAP Scholar DevOps Training! 🚀 (Node.js) — host: ${process.env.HOSTNAME || 'local'}\n`);
});

server.listen(PORT, () => {
  console.log(`Server listening on port ${PORT}`);
});

module.exports = server;
