// test_vulnerable.js
const userInput = document.getElementById('input').value;

// XSS vulnerability - line 3
document.getElementById('output').innerHTML = userInput;

// Code injection - line 6  
const result = eval(userInput);

// Insecure storage - line 9
localStorage.setItem('password', 'user-password-123');