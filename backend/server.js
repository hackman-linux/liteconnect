const express = require('express');
const sqlite3 = require('sqlite3').verbose();
const cors = require('cors');
const helmet = require('helmet');

const app = express();
const db = new sqlite3.Database(':memory:'); // In-mem for dev; swap to file later

app.use(helmet()); // Security headers
app.use(cors());
app.use(express.json());

db.serialize(() => {
  db.run("CREATE TABLE users (id INTEGER PRIMARY KEY, handle TEXT UNIQUE, bio TEXT)");
  db.run("CREATE TABLE posts (id INTEGER PRIMARY KEY, userId INTEGER, content TEXT, timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)");
});

// Basic endpoints
app.post('/users', (req, res) => {
  const { handle, bio } = req.body;
  db.run('INSERT INTO users (handle, bio) VALUES (?, ?)', [handle, bio], function(err) {
    if (err) return res.status(400).json({ error: err.message });
    res.json({ id: this.lastID });
  });
});

app.get('/posts/:userId', (req, res) => {
  db.all('SELECT * FROM posts WHERE userId = ? ORDER BY timestamp DESC', [req.params.userId], (err, rows) => {
    if (err) return res.status(400).json({ error: err.message });
    res.json(rows);
  });
});

const PORT = process.env.PORT || 3001;
app.listen(PORT, () => console.log(`🔒 LiteConnect Backend on http://localhost:${PORT}`));
