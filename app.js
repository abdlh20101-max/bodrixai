const express = require('express');
const fs = require('fs');
const path = require('path');
const yaml = require('js-yaml');

const app = express();
const PORT = process.env.PORT || 3000;

// Load spec once
let spec = {};
try {
  const file = fs.readFileSync(path.join(__dirname, 'bodrix_spec.yaml'), 'utf8');
  spec = yaml.load(file);
} catch (e) {
  console.error('Failed to load spec:', e);
}

// Serve static files
app.use(express.static(path.join(__dirname, 'public')));

// API endpoint for spec
app.get('/api/spec', (req, res) => {
  res.json(spec);
});

// Basic catchall for single-page app
app.get('*', (req, res) => {
  res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

app.listen(PORT, () => {
  console.log(`Bodrix AI server running on http://localhost:${PORT}`);
});
