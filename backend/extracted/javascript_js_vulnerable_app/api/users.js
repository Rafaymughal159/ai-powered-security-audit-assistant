
const express = require('express');
const router = express.Router();

// No authentication required - line 4
router.get('/users', (req, res) => {
    const query = `SELECT * FROM users WHERE id = ${req.query.id}`;  // SQL injection!
    db.query(query, (err, results) => {
        if (err) throw err;
        res.json(results);
    });
});

// Mass assignment vulnerability - line 13
router.post('/users', (req, res) => {
    const user = req.body;  // No input validation!
    db.query('INSERT INTO users SET ?', user, (err) => {
        if (err) throw err;
        res.json({ message: 'User created' });
    });
});

module.exports = router;
