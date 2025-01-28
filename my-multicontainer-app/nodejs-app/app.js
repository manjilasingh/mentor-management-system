const express = require('express');
const { Pool } = require('pg');

const app = express();
const port = 3000;

// PostgreSQL connection pool
const pool = new Pool({
  user: 'postgres',
  host: 'db', // Service name in docker-compose.yml
  database: 'postgres',
  password: 'password',
  port: 5432,
});

// Route to fetch users
app.get('/users', async (req, res) => {
  try {
    const result = await pool.query('SELECT * FROM users');
    res.json(result.rows); // Send users as JSON response
  } catch (err) {
    res.status(500).send('Database error: ' + err.message);
  }
});

// Test route to check if app is running
app.get('/', (req, res) => {
  res.send('Welcome to the Node.js App');
});

app.listen(port, () => {
  console.log(`Node.js app listening on port ${port}`);
});
