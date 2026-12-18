CODSOFT – Task 3

Secure Code Assessment Report

1. Project Details

Project Name: AI Personal Finance Chatbot
Language: Python, HTML, JavaScript
Framework: Flask
Database: SQLite

2. Objective

To review the application source code and identify potential security weaknesses.

3. Security Findings

Finding 1: Debug Mode Enabled

Observation: The Flask application uses debug=True.
Risk: Debug mode should not be enabled in production.
Recommendation: Disable debug mode in production.

Finding 2: Password Security

Observation: The User model contains a password field. Password hashing was not observed in the reviewed code.
Risk: Plain-text password storage would expose user credentials.
Recommendation: Use secure password hashing.

Finding 3: Missing Server-Side Authentication

Observation: The login route only renders the login page.
Risk: Users may reach protected pages without proper authentication if access controls are not implemented.
Recommendation: Implement server-side authentication and session management.

Finding 4: Client-Side Login Validation

Observation: The JavaScript login handler redirects users to the dashboard without verifying credentials with the server.
Risk: Client-side checks cannot provide reliable authentication.
Recommendation: Validate credentials on the server.

4. Recommended Security Improvements

- Use password hashing.
- Disable debug mode in production.
- Implement secure session management.
- Protect dashboard and other private routes.
- Validate user input on the server.
- Apply user-specific database access controls.

5. Tools Used

- GitHub Source Code Review
- Manual Security Assessment

6. Conclusion

The review identified security improvements related to authentication, password protection, and application configuration.

Implementing the recommended changes will help improve the application's security.

7. Project Repository

https://github.com/pothumponnuselladurai-del/AI-Finance-Chatbot
