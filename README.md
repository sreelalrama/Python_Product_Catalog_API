\# Enterprise Product Catalog \& Inventory Microservice



A production-ready RESTful Web API built with FastAPI for managing product catalogs and inventory.



\## Features



\- ✅ \*\*FastAPI Framework\*\* - High-performance async API

\- ✅ \*\*MySQL Database\*\* - Relational data storage with SQLAlchemy ORM

\- ✅ \*\*JWT Authentication\*\* - Mock token-based security

\- ✅ \*\*Pagination \& Filtering\*\* - Efficient data retrieval

\- ✅ \*\*Docker Containerization\*\* - Easy deployment

\- ✅ \*\*Alembic Migrations\*\* - Database version control

\- ✅ \*\*OpenAPI Documentation\*\* - Auto-generated API docs

\- ✅ \*\*Clean Architecture\*\* - Layered design pattern



\## Project Structure



```

.

├── app/

│   ├── api/

│   │   ├── endpoints/

│   │   │   ├── products.py      # Product endpoints

│   │   │   └── auth.py          # Authentication endpoint

│   │   └── schemas/

│   │       └── product.py       # Pydantic models

│   ├── core/

│   │   ├── config.py            # Configuration settings

│   │   └── auth.py              # JWT authentication

│   ├── db/

│   │   ├── session.py           # Database session

│   │   └── models/

│   │       └── product.py       # SQLAlchemy models

│   ├── crud/

│   │   └── product.py           # Business logic layer

│   └── main.py                  # Application entry point

├── alembic/                     # Database migrations

├── Dockerfile

├── docker-compose.yml

└── requirements.txt

```



\## Quick Start



\### Prerequisites



\- Docker

\- Docker Compose



\### Running the Application



1\. \*\*Clone the repository and navigate to the project directory\*\*



2\. \*\*Start all services\*\*:

&nbsp;  ```bash

&nbsp;  docker-compose up -d

&nbsp;  ```



3\. \*\*Access the services\*\*:

&nbsp;  - API: http://localhost:8000

&nbsp;  - API Documentation: http://localhost:8000/api/v1/docs

&nbsp;  - Adminer (Database UI): http://localhost:8080



\### Running Database Migrations



```bash

\# Generate a new migration

docker-compose exec api alembic revision --autogenerate -m "Initial migration"



\# Apply migrations

docker-compose exec api alembic upgrade head

```



\## API Endpoints



\### Authentication



\#### Get Access Token (Mock)

```http

POST /api/v1/auth/token

Content-Type: application/json



{

&nbsp; "username": "testuser"

}

```



Response:

```json

{

&nbsp; "access\_token": "eyJhbGc...",

&nbsp; "token\_type": "bearer"

}

```



\### Products



\#### Create Product (Protected)

```http

POST /api/v1/products/

Authorization: Bearer <token>

Content-Type: application/json



{

&nbsp; "name": "Laptop Pro 15",

&nbsp; "description": "High-performance laptop",

&nbsp; "sku": "LAP-PRO-15-001",

&nbsp; "category": "Electronics",

&nbsp; "price": 1299.99,

&nbsp; "stock\_quantity": 50

}

```



\#### Get Product by ID

```http

GET /api/v1/products/{product\_id}

```



\#### List Products with Pagination

```http

GET /api/v1/products/?page=1\&size=10\&category=Electronics

```



Query Parameters:

\- `page` (optional): Page number (default: 1)

\- `size` (optional): Items per page (default: 10, max: 100)

\- `category` (optional): Filter by category



\#### Update Product (Protected)

```http

PATCH /api/v1/products/{product\_id}

Authorization: Bearer <token>

Content-Type: application/json



{

&nbsp; "price": 1199.99,

&nbsp; "stock\_quantity": 45

}

```



\## Authentication



The API uses JWT tokens for authentication. Protected endpoints (POST, PATCH) require a valid token.



\*\*To authenticate\*\*:



1\. Get a token from `/api/v1/auth/token`

2\. Include it in the Authorization header: `Bearer <token>`



\*\*Note\*\*: This is a mock authentication system for demonstration. In production, implement proper user management and credential validation.



\## Database Access



Use Adminer to inspect the database:

1\. Navigate to http://localhost:8080

2\. Login with:

&nbsp;  - \*\*System\*\*: MySQL

&nbsp;  - \*\*Server\*\*: db

&nbsp;  - \*\*Username\*\*: catalog\_user

&nbsp;  - \*\*Password\*\*: catalog\_password

&nbsp;  - \*\*Database\*\*: product\_catalog



\## Development



\### Local Development without Docker



1\. \*\*Install dependencies\*\*:

&nbsp;  ```bash

&nbsp;  pip install -r requirements.txt

&nbsp;  ```



2\. \*\*Set environment variables\*\*:

&nbsp;  ```bash

&nbsp;  export MYSQL\_HOST=localhost

&nbsp;  export MYSQL\_USER=catalog\_user

&nbsp;  export MYSQL\_PASSWORD=catalog\_password

&nbsp;  export MYSQL\_DATABASE=product\_catalog

&nbsp;  ```



3\. \*\*Run the application\*\*:

&nbsp;  ```bash

&nbsp;  uvicorn app.main:app --reload

&nbsp;  ```



\### Running Tests



```bash

\# Install test dependencies

pip install pytest pytest-asyncio httpx



\# Run tests

pytest

```



\## Configuration



Configuration is managed through environment variables in `app/core/config.py`:



\- `MYSQL\_USER` - Database username

\- `MYSQL\_PASSWORD` - Database password

\- `MYSQL\_HOST` - Database host

\- `MYSQL\_PORT` - Database port

\- `MYSQL\_DATABASE` - Database name

\- `SECRET\_KEY` - JWT secret key

\- `ACCESS\_TOKEN\_EXPIRE\_MINUTES` - Token expiration time



\## Production Considerations



Before deploying to production:



1\. \*\*Change the SECRET\_KEY\*\* in `app/core/config.py` to a secure random value

2\. \*\*Implement real user authentication\*\* with password hashing

3\. \*\*Add rate limiting\*\* to prevent abuse

4\. \*\*Enable HTTPS\*\* for secure communication

5\. \*\*Set up proper logging\*\* and monitoring

6\. \*\*Configure database backups\*\*

7\. \*\*Add input sanitization\*\* for additional security

8\. \*\*Implement proper error handling\*\* and user feedback

9\. \*\*Add unit and integration tests\*\*

10\. \*\*Set up CI/CD pipelines\*\*



\## Technology Stack



\- \*\*FastAPI\*\* - Modern Python web framework

\- \*\*SQLAlchemy\*\* - SQL toolkit and ORM

\- \*\*MySQL\*\* - Relational database

\- \*\*Pydantic\*\* - Data validation

\- \*\*Alembic\*\* - Database migrations

\- \*\*PyJWT\*\* - JSON Web Token implementation

\- \*\*Uvicorn\*\* - ASGI server

\- \*\*Docker\*\* - Containerization



\## License



MIT License

