# Notes App

A FastAPI-based REST API application for managing notes and user authentication. This project provides a complete backend solution with database migrations, user authentication, and note management endpoints.

## Features

- **User Authentication**: JWT-based authentication and authorization
- **User Management**: Create and manage user accounts
- **Notes Management**: Create, read, update, and delete notes
- **Database Migrations**: Alembic-managed database versioning
- **RESTful API**: Fully documented API endpoints with FastAPI
- **Security**: Password hashing and token-based authentication

## Project Structure

```
notes_app/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── api/
│   │   └── v1/
│   │       ├── api.py          # API router configuration
│   │       └── endpoints/
│   │           ├── auth.py     # Authentication endpoints
│   │           ├── notes.py    # Note management endpoints
│   │           └── users.py    # User management endpoints
│   ├── core/
│   │   ├── config.py           # Application configuration
│   │   └── security.py         # Security utilities (JWT, password hashing)
│   ├── crud/
│   │   ├── crud_note.py        # Note CRUD operations
│   │   └── crud_user.py        # User CRUD operations
│   ├── db/
│   │   ├── base.py             # Database base models
│   │   └── session.py          # Database session management
│   ├── models/
│   │   ├── note.py             # Note SQLAlchemy model
│   │   └── user.py             # User SQLAlchemy model
│   └── schemas/
│       ├── note.py             # Note Pydantic schemas
│       ├── token.py            # Token schemas
│       └── user.py             # User Pydantic schemas
├── alembic/                    # Database migrations
├── tests/                      # Test suite
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Prerequisites

- Python 3.8+
- PostgreSQL (or another SQL database)
- pip (Python package manager)
- Virtual environment (recommended)

## Installation

1. **Clone the repository** (if applicable):

   ```bash
   git clone <repository-url>
   cd notes_app
   ```

2. **Create a virtual environment**:

   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - **Windows (PowerShell)**:
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - **Windows (CMD)**:
     ```cmd
     venv\Scripts\activate.bat
     ```
   - **macOS/Linux**:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**:
   Create a `.env` file in the project root with the following configuration:

   ```
   DATABASE_URL=postgresql://user:password@localhost/notes_db
   SECRET_KEY=your-secret-key-here
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

6. **Run database migrations**:
   ```bash
   alembic upgrade head
   ```

## Usage

### Start the development server:

```bash
python -m uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

**Note**: Ensure your `.env` file is properly configured and your PostgreSQL database is running before starting the server.

### API Documentation:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`
- **API Root**: `http://localhost:8000/` - Returns a welcome message

### Available Endpoints:

#### Authentication

- `POST /api/v1/auth/login` - User login
- `POST /api/v1/auth/logout` - User logout

#### Users

- `GET /api/v1/users/me` - Get current user info
- `POST /api/v1/users/` - Create new user
- `GET /api/v1/users/{user_id}` - Get user by ID

#### Notes

- `GET /api/v1/notes/` - List all notes
- `POST /api/v1/notes/` - Create a new note
- `GET /api/v1/notes/{note_id}` - Get note by ID
- `PUT /api/v1/notes/{note_id}` - Update a note
- `DELETE /api/v1/notes/{note_id}` - Delete a note

## Database Migrations

### Create a new migration:

```bash
alembic revision --autogenerate -m "Description of changes"
```

### Apply migrations:

```bash
alembic upgrade head
```

### Revert migrations:

```bash
alembic downgrade -1
```

## Testing

Run tests using pytest:

```bash
pytest
```

For verbose output:

```bash
pytest -v
```

## Environment Variables

The application uses the following environment variables (defined in `.env` file):

- `DATABASE_URL` - PostgreSQL connection string
- `SECRET_KEY` - Secret key for JWT token signing (use a strong, random key in production)
- `ALGORITHM` - JWT algorithm (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES` - JWT token expiration time in minutes

## Configuration

Application settings are configured in [app/core/config.py](app/core/config.py). You can customize:

- Database URL
- JWT secret key
- Token expiration time
- CORS settings

## Security

- Passwords are hashed using bcrypt with secure hashing
- Authentication uses JWT (JSON Web Tokens) for stateless auth
- All sensitive endpoints require JWT authentication
- CORS is configured (currently allowing all origins - configure for production)
- Environment variables protect sensitive credentials

## Contributing

1. Create a feature branch
2. Make your changes
3. Write or update tests
4. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For issues and questions, please open an issue on the project repository.

## Development Notes

- The API uses SQLAlchemy ORM for database interactions
- Pydantic models are used for request/response validation
- Alembic handles database schema versioning and migrations
- FastAPI automatically generates interactive API documentation
