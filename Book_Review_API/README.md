How to Run the Project Locally:

This project was built using Django and Django REST Framework. Running it locally requires setting up a Python environment and applying database migrations.
After cloning the repository, the project is initialized by creating a virtual environment to isolate dependencies, then installing all required packages from requirements.txt. Once the dependencies are installed, database migrations are applied to create the necessary tables for books, reviews, and users. Finally, a superuser can be created to access the Django admin panel, and the development server is started locally.
At this point, the API becomes available at:

http://127.0.0.1:8000/

How to Test Each Endpoint (Postman):

The API follows REST principles, where each feature is accessed through specific endpoints using standard HTTP methods (GET, POST, PUT, DELETE).
Authentication Flow:
Before testing protected endpoints, a user must first register and obtain a JWT token.

1. Register a new user

POST /api/register/

2. Login to obtain token

POST /api/token/

The response includes:

Access token (used for authentication)
Refresh token (used to renew the access token)
Using Postman:

To access protected endpoints, the access token must be included in the request headers:

Authorization: Bearer <access_token>

Example endpoints:

GET /api/books/ → retrieve all books (public access)
POST /api/books/ → add a book (admin only, requires authentication)
Using curl


Authentication Mechanism (JWT):

This project uses JSON Web Token (JWT) authentication implemented using djangorestframework-simplejwt.

Instead of using server-side sessions, the system generates a token after successful login. This token represents the user identity and is included in every request to verify access.

How it works:
The user logs in with valid credentials.
The server generates:
Access token (short-lived)
Refresh token (long-lived)
The access token is sent in the request headers for authentication.
The server decodes the token on each request to identify the user and determine permissions.
When the access token expires, the refresh token is used to obtain a new access token without requiring the user to log in again.

Why JWT was used:
JWT was chosen because it:

Provides a stateless authentication system
Improves scalability
Fits RESTful API architecture
Offers secure and efficient token-based authentication for web and mobile clients

Permission Handling:
The system implements role-based access control:

Unauthenticated users can view books and reviews only
Authenticated users can create reviews
Review owners can edit and delete their own reviews
Admin users have full control over books (create, update, delete)

Summary:
This API was designed as a real-world backend system demonstrating secure authentication, authorization, and structured RESTful design. JWT authentication ensures secure and scalable access control across all endpoints.