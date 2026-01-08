
// Insecure configuration
module.exports = {
    database: {
        host: 'localhost',
        user: 'admin',
        password: 'admin123',  // Hardcoded password
        database: 'myapp'
    },
    api: {
        key: 'sk-1234567890abcdef',  // Hardcoded API key
        endpoint: 'http://api.example.com'  // HTTP instead of HTTPS
    },
    jwt: {
        secret: 'my-super-secret-jwt-key',  // Hardcoded JWT secret
        expiresIn: '1y'  // Too long expiration
    }
};
