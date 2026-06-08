const express = require('express'); //web server
const sqlite3 = require('sqlite3').verbose(); //database
const app = express();

//This middleware allows us to parse JSON bodies in requests, without this request.body will be undefined
app.use(express.json());

//Create a new SQLite database in memory (this will run on our RAM)
const db = new sqlite3.Database(':memory:');

//db.serialize will ensure that queries run sequentially
//creating table

db.serialize(() => {
    db.run("CREATE TABLE users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, email TEXT)");
    console.log("Local database and 'users' table created.");
});

// The Write API (Web Tier talking to Data Tier)
app.post('/users', (req, res) => {
    const { name, email } = req.body;

    // The '?' is a parameterized query to prevent SQL injection
    db.run("INSERT INTO users (name, email) VALUES (?, ?)", [name, email], function(err) {
        if (err) {
            console.error("Error inserting user:", err);
            return res.status(500).json({ error: "Failed to create user" });
        }
        // 'this.lastID' gives us the ID of the newly inserted user
        res.status(201).json({ id: this.lastID, name, email });
    });
});

// The Read API
app.get('/users', (req, res) => {
  db.all("SELECT * FROM users", [], (err, rows) => {
    if (err) {
      return res.status(500).send({ error: err.message });
    }
    res.status(200).send(rows);
  });
});

const PORT = 3000;
app.listen(PORT, () => {
  console.log(`Single server architecture running on http://localhost:${PORT}`);
});