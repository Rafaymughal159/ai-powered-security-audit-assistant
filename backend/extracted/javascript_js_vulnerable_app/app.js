
const express = require('express');
const app = express();

// XSS vulnerability - line 6
app.get('/user-input', (req, res) => {
    const userInput = req.query.input;
    res.send(`<div>${userInput}</div>`);  // XSS risk
});

// Code injection - line 11
app.post('/execute', (req, res) => {
    const code = req.body.code;
    const result = eval(code);  // Dangerous!
    res.json({ result });
});

// Command injection - line 16
app.get('/system', (req, res) => {
    const { exec } = require('child_process');
    const command = req.query.cmd;
    exec(command, (error, stdout) => {  // Command injection!
        res.send(stdout);
    });
});

// Insecure storage - line 24
const secretKey = "super-secret-key-12345";  // Hardcoded secret
localStorage.setItem('apiKey', secretKey);   // Storing in localStorage

// Insecure HTTP requests - line 28
const http = require('http');  // Should use https
http.get('http://api.example.com/data', (res) => {
    let data = '';
    res.on('data', (chunk) => data += chunk);
    res.on('end', () => console.log(data));
});

// Unsafe regex - line 35
const unsafeRegex = /(a+)+$/;  // ReDoS vulnerability

app.listen(3000, () => {
    console.log('Server running on http://localhost:3000');
});
