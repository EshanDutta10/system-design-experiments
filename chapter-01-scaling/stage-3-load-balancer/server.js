const express = require('express');
const { Pool } = require('pg');
const os = require('os'); // OS to get the container's hostname for logging and understanding of load balancer

const app = express();
app.use(express.json());

// Set up the connection to the Postgres container using the environment variables from docker-compose.yml
const pool = new Pool({
  host: process.env.DB_HOST,
  user: process.env.DB_USER,
  password: process.env.DB_PASSWORD,
  database: process.env.DB_NAME,
  port: 5432,
});

// Initialize the table when the server starts
// Initialize the table with Retry Logic
const initDB = async (retries = 5) => {
  while (retries > 0) {
    try {
      await pool.query(`
        CREATE TABLE IF NOT EXISTS users (
          id SERIAL PRIMARY KEY,
          name VARCHAR(100) NOT NULL,
          email VARCHAR(100) NOT NULL
        );
      `);
      console.log("✅ Connected to Postgres and 'users' table is ready.");
      return; // Exit the loop if successful
    } catch (err) {
      console.error(`⚠️ Database not ready yet. Retries left: ${retries - 1}`);
      retries -= 1;
      // Wait for 2 seconds before trying again
      await new Promise(res => setTimeout(res, 2000));
    }
  }
  console.error("❌ Could not connect to the database after multiple attempts.");
};
initDB();

// The Write API
app.post('/users', async (req, res) => {
  const { name, email } = req.body;
  try {
    // Postgres uses $1, $2 for parameterized queries to prevent SQL Injection
    // RETURNING * tells Postgres to send back the newly created row automatically
    const result = await pool.query(
      "INSERT INTO users (name, email) VALUES ($1, $2) RETURNING *",
      [name, email]
    );
    res.status(201).json(result.rows[0]);
  } catch (err) {
    console.error("Error inserting user:", err);
    res.status(500).json({ error: "Failed to create user" });
  }
});

// The Read API
app.get('/users', async (req, res) => {
  try {
    const result = await pool.query("SELECT * FROM users");
    // We wrap the result in an object that includes the server ID
    res.status(200).json({
      handledBy: os.hostname(), 
      data: result.rows
    });
  } catch (err) {
    res.status(500).json({ error: "Failed to fetch users" });
  }
});

const PORT = 3000;
app.listen(PORT, () => console.log(`Stage 2 Web Tier running on port ${PORT}`));