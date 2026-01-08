
// XSS via innerHTML - line 2
function displayUserInput() {
    const userInput = document.getElementById('input').value;
    document.getElementById('output').innerHTML = userInput;  // XSS!
}

// DOM manipulation vulnerabilities - line 7
function updateContent() {
    const content = location.hash.substring(1);
    document.write(content);  // XSS via document.write
}

// Insecure postMessage - line 12
window.addEventListener('message', (event) => {
    // Missing origin validation
    processMessage(event.data);  // Accept messages from any origin
});

// LocalStorage abuse - line 17
function saveCredentials() {
    const password = document.getElementById('password').value;
    localStorage.setItem('userPassword', password);  // Storing password!
    sessionStorage.setItem('creditCard', '1234-5678-9012-3456');  // Credit card!
}

// Unsafe URL handling - line 22
function redirectUser() {
    const url = new URLSearchParams(window.location.search).get('redirect');
    window.location = url;  // Open redirect vulnerability
}

// Clickjacking vulnerability - line 27
document.getElementById('important-button').style.opacity = '0.1';
document.getElementById('important-button').style.position = 'absolute';
