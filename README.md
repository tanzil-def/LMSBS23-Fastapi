# 📚 Library Management System (LMS) 

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy)](https://www.sqlalchemy.org/)
[![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)](https://www.mysql.com/)
[![JWT](https://img.shields.io/badge/JWT-black?style=for-the-badge&logo=JSON%20web%20tokens)](https://jwt.io/)
[![Python](https://img.shields.io/badge/Python-3.12+-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

An industry-level, high-performance **Library Management System** backend built with **FastAPI**, **Asynchronous SQLAlchemy (2.0+)**, and **MySQL**. Designed for scalability, security, and seamless API integration.

---

## 📖 Table of Contents

- [🚀 Key Features](#-key-features)
- [🛠️ Tech Stack](#️-tech-stack)
- [🗄️ Database Design & Schema](#️-database-design--schema)
- [📁 Project Structure](#-project-structure)
- [⚙️ Prerequisites](#️-prerequisites)
- [📦 Installation & Setup](#-installation--setup)
- [🚀 Running the Application](#-running-the-application)
- [🗺️ API Endpoint Map](#️-api-endpoint-map)
- [📝 API Documentation with Examples](#-api-documentation-with-examples)
- [🔐 Authentication & Authorization](#-authentication--authorization)
- [🛡️ Exception Handling](#️-exception-handling)
- [📋 Database Migrations](#-database-migrations)
- [🧪 Testing](#-testing)
- [📂 File Upload Configuration](#-file-upload-configuration)
- [🔧 Environment Variables](#-environment-variables)
- [🚀 Deployment](#-deployment)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)
- [👨‍💻 Author](#-author)

---

## 🚀 Key Features

✅ **Modern Async Architecture** - Fully asynchronous codebase using `aiomysql` and `AsyncSession` for high-performance concurrent requests

✅ **Security First** - JWT-based authentication with role-based access control (RBAC) and bcrypt password hashing

✅ **Data Integrity** - Normalized MySQL schema with Alembic version-controlled migrations ensuring data consistency

✅ **Developer Friendly** - Auto-generated Swagger/OpenAPI documentation with interactive examples at `/docs`

✅ **Multimedia Support** - Native support for Book Covers (Images), E-books (PDF), and Audio Books (MP3)

✅ **CORS Enabled** - Ready for frontend integration with React, Vue, Vite, and other modern frameworks

✅ **Comprehensive Error Handling** - Consistent JSON error responses with detailed messages and HTTP status codes

✅ **Scalable Design** - RESTful API structure following industry best practices

---

## 🛠️ Tech Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| **Framework** | FastAPI | 0.104+ |
| **Language** | Python | 3.12+ |
| **Database** | MySQL | 8.0+ |
| **ORM** | SQLAlchemy | 2.0+ (Async) |
| **Async Driver** | aiomysql | Latest |
| **Migrations** | Alembic | Latest |
| **Validation** | Pydantic | V2 |
| **Authentication** | JWT (Python-jose) | Latest |
| **Password Hashing** | Passlib + Bcrypt | Latest |
| **CORS Middleware** | FastAPI CORS | Built-in |
| **File Upload** | python-multipart | Latest |

---

## 🗄️ Database Design & Schema

The system uses a **highly normalized relational database design** to ensure data integrity, scalability, and consistency.

### Entity Relationship Diagram

```
┌─────────────┐         ┌─────────────┐         ┌──────────────┐
│   USERS     │────────→│   BORROWS   │←────────│    BOOKS     │
│             │         │             │         │              │
│ id (PK)     │         │ id (PK)     │         │ id (PK)      │
│ username    │         │ user_id(FK) │         │ title        │
│ email       │         │ book_id(FK) │         │ author       │
│ password    │         │ borrow_date │         │ category_id  │
│ role        │         │ due_date    │         │ format       │
│ is_active   │         │ status      │         │ copies_total │
└─────────────┘         └─────────────┘         │ copies_avail │
                               │                 └──────────────┘
                               │
                        ┌──────▼───────┐
                        │  BOOKINGS    │
                        │              │
                        │ id (PK)      │
                        │ user_id(FK)  │
                        │ book_id(FK)  │
                        │ booking_date │
                        │ status       │
                        └──────────────┘
                               │
                        ┌──────▼───────┐
                        │   REVIEWS    │
                        │              │
                        │ id (PK)      │
                        │ user_id(FK)  │
                        │ book_id(FK)  │
                        │ rating       │
                        │ comment      │
                        │ created_at   │
                        └──────────────┘
```

### Database Tables Schema

#### 1. **users** - User Accounts & Profiles
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | INT | PK, AUTO_INCREMENT | Unique user identifier |
| `username` | VARCHAR(50) | UNIQUE, NOT NULL | Unique login username |
| `email` | VARCHAR(255) | UNIQUE, NOT NULL | Unique contact email |
| `password` | VARCHAR(255) | NOT NULL | Bcrypt hashed password |
| `role` | ENUM('ADMIN', 'USER') | NOT NULL, DEFAULT='USER' | User permission role |
| `is_active` | BOOLEAN | DEFAULT=TRUE | Account status flag |
| `created_at` | TIMESTAMP | DEFAULT=NOW() | Account creation timestamp |
| `updated_at` | TIMESTAMP | ON UPDATE CURRENT_TIMESTAMP | Last update timestamp |

#### 2. **books** - Book Inventory & Details
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | INT | PK, AUTO_INCREMENT | Unique book identifier |
| `title` | VARCHAR(200) | NOT NULL | Book title |
| `author` | VARCHAR(100) | NOT NULL | Author/Writer name |
| `isbn` | VARCHAR(20) | UNIQUE | International Standard Book Number |
| `category_id` | INT | FK → categories.id | Book category reference |
| `description` | TEXT | | Book summary/description |
| `format` | ENUM('HARD_COPY', 'E_BOOK', 'AUDIO_BOOK') | NOT NULL | Book format type |
| `copies_total` | INT | NOT NULL | Total inventory count |
| `copies_available` | INT | NOT NULL | Currently available copies |
| `cover_image_path` | VARCHAR(255) | | Path to book cover image |
| `pdf_path` | VARCHAR(255) | | Path to e-book PDF file |
| `audio_path` | VARCHAR(255) | | Path to audiobook MP3 file |
| `publication_year` | INT | | Year of publication |
| `publisher` | VARCHAR(100) | | Publisher name |
| `created_at` | TIMESTAMP | DEFAULT=NOW() | Record creation time |
| `updated_at` | TIMESTAMP | ON UPDATE CURRENT_TIMESTAMP | Last modification time |

#### 3. **categories** - Book Categories
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | INT | PK, AUTO_INCREMENT | Category identifier |
| `name` | VARCHAR(100) | UNIQUE, NOT NULL | Category name |
| `description` | TEXT | | Category description |

#### 4. **borrows** - Book Lending Transactions
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | INT | PK, AUTO_INCREMENT | Unique transaction ID |
| `user_id` | INT | FK → users.id, NOT NULL | Borrowing user |
| `book_id` | INT | FK → books.id, NOT NULL | Borrowed book |
| `borrow_date` | DATE | NOT NULL | Issuance date |
| `due_date` | DATE | NOT NULL | Expected return date |
| `return_date` | DATE | | Actual return date (NULL if not returned) |
| `status` | ENUM('REQUESTED', 'ACTIVE', 'RETURNED', 'OVERDUE') | DEFAULT='REQUESTED' | Loan status |
| `fine_amount` | DECIMAL(10,2) | DEFAULT=0 | Late return fine (if applicable) |
| `created_at` | TIMESTAMP | DEFAULT=NOW() | Record creation |
| `updated_at` | TIMESTAMP | ON UPDATE CURRENT_TIMESTAMP | Last update |

#### 5. **bookings** - Book Reservations
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | INT | PK, AUTO_INCREMENT | Reservation ID |
| `user_id` | INT | FK → users.id, NOT NULL | User making reservation |
| `book_id` | INT | FK → books.id, NOT NULL | Reserved book |
| `booking_date` | DATE | NOT NULL | Reservation date |
| `status` | ENUM('PENDING', 'CONFIRMED', 'CANCELLED') | DEFAULT='PENDING' | Booking status |
| `created_at` | TIMESTAMP | DEFAULT=NOW() | Creation timestamp |

#### 6. **reviews** - Book Reviews & Ratings
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | INT | PK, AUTO_INCREMENT | Review ID |
| `user_id` | INT | FK → users.id, NOT NULL | Reviewer user |
| `book_id` | INT | FK → books.id, NOT NULL | Reviewed book |
| `rating` | INT | CHECK (rating BETWEEN 1 AND 5) | Star rating 1-5 |
| `comment` | TEXT | | Review comment/feedback |
| `created_at` | TIMESTAMP | DEFAULT=NOW() | Review creation |
| `updated_at` | TIMESTAMP | ON UPDATE CURRENT_TIMESTAMP | Last edit |

---

## 📁 Project Structure

```
LMSBS-Fastapi/
│
├── 📂 alembic/                          # Database migration scripts
│   ├── versions/                        # Migration version files
│   ├── env.py                           # Alembic environment configuration
│   ├── script.py.mako                   # Migration template
│   └── alembic.ini                      # Alembic configuration
│
├── 📂 app/                              # Main application package
│   ├── 📂 core/                         # Core configurations & utilities
│   │   ├── __init__.py
│   │   ├── config.py                    # Environment variables & settings
│   │   ├── database.py                  # Database connection & session
│   │   ├── exceptions.py                # Custom exception classes
│   │   ├── security.py                  # JWT & password utilities
│   │   └── constants.py                 # Application constants
│   │
│   ├── 📂 models/                       # SQLAlchemy ORM models
│   │   ├── __init__.py
│   │   ├── user.py                      # User model
│   │   ├── book.py                      # Book model
│   │   ├── category.py                  # Category model
│   │   ├── borrow.py                    # Borrow transaction model
│   │   ├── booking.py                   # Booking reservation model
│   │   └── review.py                    # Review model
│   │
│   ├── 📂 schemas/                      # Pydantic V2 validation schemas
│   │   ├── __init__.py
│   │   ├── user_schema.py               # User request/response schemas
│   │   ├── book_schema.py               # Book request/response schemas
│   │   ├── borrow_schema.py             # Borrow request/response schemas
│   │   ├── booking_schema.py            # Booking request/response schemas
│   │   ├── review_schema.py             # Review request/response schemas
│   │   └── common_schema.py             # Common/shared schemas
│   │
│   ├── 📂 crud/                         # Database CRUD operations
│   │   ├── __init__.py
│   │   ├── user_crud.py                 # User database operations
│   │   ├── book_crud.py                 # Book database operations
│   │   ├── borrow_crud.py               # Borrow database operations
│   │   ├── booking_crud.py              # Booking database operations
│   │   └── review_crud.py               # Review database operations
│   │
│   ├── 📂 routers/                      # API route handlers (Controllers)
│   │   ├── __init__.py
│   │   ├── auth.py                      # Authentication endpoints
│   │   ├── books.py                     # Book management endpoints
│   │   ├── borrows.py                   # Borrowing system endpoints
│   │   ├── bookings.py                  # Booking/reservation endpoints
│   │   ├── reviews.py                   # Review endpoints
│   │   ├── users.py                     # User management endpoints
│   │   └── health.py                    # Health check endpoint
│   │
│   ├── 📂 services/                     # Business logic layer (Optional)
│   │   ├── __init__.py
│   │   ├── file_service.py              # File upload/download logic
│   │   ├── email_service.py             # Email notification logic
│   │   └── report_service.py            # Report generation logic
│   │
│   ├── dependencies.py                  # Shared dependencies (Auth, DB)
│   ├── main.py                          # FastAPI app entry point
│   └── __init__.py
│
├── 📂 media/                            # Uploaded multimedia files
│   ├── book-covers/                     # Book cover images
│   ├── ebooks/                          # PDF e-books
│   └── audiobooks/                      # MP3 audiobook files
│
├── 📂 tests/                            # Unit & integration tests
│   ├── __init__.py
│   ├── conftest.py                      # Pytest configuration
│   ├── test_auth.py                     # Authentication tests
│   ├── test_books.py                    # Book endpoint tests
│   ├── test_borrows.py                  # Borrow endpoint tests
│   └── test_integration.py              # End-to-end tests
│
├── 📂 logs/                             # Application logs (generated)
│   └── app.log
│
├── .env                                 # Environment variables (DO NOT COMMIT)
├── .env.example                         # Example environment template
├── .gitignore                           # Git ignore rules
├── requirements.txt                     # Project dependencies
├── requirements-dev.txt                 # Development dependencies
├── README.md                            # This file
├── LICENSE                              # MIT License
└── docker-compose.yml                   # Docker container orchestration
```

---

## ⚙️ Prerequisites

Before setting up the project, ensure you have the following installed:

**System Requirements:**
- Python 3.12+ (Check with `python --version`)
- MySQL Server 8.0+ (Running locally or remotely)
- pip (Python package manager)
- Git (for cloning the repository)

**Database Setup:**
- MySQL server should be running and accessible
- Create a database for the application:

```sql
CREATE DATABASE library;
CREATE USER 'tanzil'@'localhost' IDENTIFIED BY 'your_secure_password';
GRANT ALL PRIVILEGES ON library.* TO 'tanzil'@'localhost';
FLUSH PRIVILEGES;
```

---

## 📦 Installation & Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/tanzil-def/LMSBS-Fastapi.git
cd LMSBS-Fastapi
```

### Step 2: Create Virtual Environment

```bash
# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate

# Windows
python -m venv .venv
.venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
# Upgrade pip first
pip install --upgrade pip

# Install project requirements
pip install -r requirements.txt

# (Optional) For development with testing tools
pip install -r requirements-dev.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root by copying `.env.example`:

```bash
cp .env.example .env
```

Edit `.env` with your configuration:

```env
# Database Configuration
MYSQL_URL=mysql+aiomysql://tanzil:your_password@localhost:3306/library

# JWT Configuration
SECRET_KEY=your_super_secret_key_here_change_me_in_production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

# Application Settings
DEBUG=True
ENVIRONMENT=development
LOG_LEVEL=INFO

# File Upload Settings
MAX_FILE_SIZE=10485760  # 10MB in bytes
UPLOAD_DIR=./media
ALLOWED_EXTENSIONS=jpg,jpeg,png,pdf,mp3

# CORS Settings
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173,http://127.0.0.1:3000
```

### Step 5: Initialize Database with Migrations

```bash
# Create all tables using Alembic migrations
alembic upgrade head

# Verify tables created
mysql -u tanzil -p library -e "SHOW TABLES;"
```

### Step 6: (Optional) Seed Initial Data

```bash
# Run a seed script if available
python scripts/seed_db.py
```

---

## 🚀 Running the Application

### Standard Development Mode

```bash
# Start the FastAPI server with auto-reload
uvicorn app.main:app --reload

# Server runs at: http://127.0.0.1:8000
```

### With Custom Port

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Production Mode (without reload)

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Using Gunicorn (Production)

```bash
pip install gunicorn uvicorn[standard]
gunicorn app.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

**Access Points:**
- **API Base URL:** `http://127.0.0.1:8000`
- **Interactive API Docs (Swagger UI):** `http://127.0.0.1:8000/docs`
- **Alternative API Docs (ReDoc):** `http://127.0.0.1:8000/redoc`
- **OpenAPI Schema:** `http://127.0.0.1:8000/openapi.json`

---

## 🗺️ API Endpoint Map

### 🔑 Authentication Endpoints

| Method | Endpoint | Description | Auth Required | Role |
|--------|----------|-------------|----------------|------|
| `POST` | `/api/auth/register` | Register new user account | ❌ | PUBLIC |
| `POST` | `/api/auth/login` | Authenticate & get JWT token | ❌ | PUBLIC |
| `POST` | `/api/auth/refresh` | Refresh expired JWT token | ✅ | USER |
| `POST` | `/api/auth/logout` | Invalidate current token | ✅ | USER |
| `GET` | `/api/auth/me` | Get current user profile | ✅ | USER |

### 📖 Book Management Endpoints

| Method | Endpoint | Description | Auth | Role |
|--------|----------|-------------|------|------|
| `GET` | `/api/books/list` | Get all books (paginated) | ❌ | PUBLIC |
| `GET` | `/api/books/search` | Search books by title/author | ❌ | PUBLIC |
| `GET` | `/api/books/{id}` | Get specific book details | ❌ | PUBLIC |
| `POST` | `/api/books/create` | Create new book (with files) | ✅ | ADMIN |
| `PUT` | `/api/books/{id}` | Update book information | ✅ | ADMIN |
| `DELETE` | `/api/books/{id}` | Delete book from system | ✅ | ADMIN |
| `GET` | `/api/books/{id}/availability` | Check book availability | ❌ | PUBLIC |

### 🔄 Borrowing System Endpoints

| Method | Endpoint | Description | Auth | Role |
|--------|----------|-------------|------|------|
| `POST` | `/api/borrows/request` | Request to borrow a book | ✅ | USER |
| `GET` | `/api/borrows/my-loans` | Get user's active loans | ✅ | USER |
| `GET` | `/api/borrows/history` | Get user's loan history | ✅ | USER |
| `POST` | `/api/borrows/{id}/return` | Return a borrowed book | ✅ | USER |
| `GET` | `/api/borrows/{id}` | Get specific borrow details | ✅ | USER/ADMIN |
| `GET` | `/api/borrows/admin/all` | View all borrows (paginated) | ✅ | ADMIN |
| `POST` | `/api/borrows/{id}/accept` | Admin approves borrow request | ✅ | ADMIN |
| `POST` | `/api/borrows/{id}/reject` | Admin rejects borrow request | ✅ | ADMIN |

### 📅 Booking/Reservation Endpoints

| Method | Endpoint | Description | Auth | Role |
|--------|----------|-------------|------|------|
| `POST` | `/api/bookings/create` | Make a book reservation | ✅ | USER |
| `GET` | `/api/bookings/my-bookings` | Get user's reservations | ✅ | USER |
| `DELETE` | `/api/bookings/{id}` | Cancel a reservation | ✅ | USER |
| `GET` | `/api/bookings/admin/all` | View all bookings | ✅ | ADMIN |

### ⭐ Review Endpoints

| Method | Endpoint | Description | Auth | Role |
|--------|----------|-------------|------|------|
| `POST` | `/api/reviews/create` | Submit book review & rating | ✅ | USER |
| `GET` | `/api/reviews/book/{id}` | Get reviews for a book | ❌ | PUBLIC |
| `PUT` | `/api/reviews/{id}` | Update own review | ✅ | USER |
| `DELETE` | `/api/reviews/{id}` | Delete own review | ✅ | USER |
| `GET` | `/api/reviews/user/{id}` | Get user's reviews | ✅ | USER |

### 👥 User Management Endpoints (Admin Only)

| Method | Endpoint | Description | Auth | Role |
|--------|----------|-------------|------|------|
| `GET` | `/api/users/list` | Get all users (paginated) | ✅ | ADMIN |
| `GET` | `/api/users/{id}` | Get user details | ✅ | ADMIN |
| `PUT` | `/api/users/{id}` | Update user information | ✅ | ADMIN |
| `DELETE` | `/api/users/{id}` | Deactivate/delete user | ✅ | ADMIN |

### 🏥 Health Check

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/health` | API health & status check |
| `GET` | `/api/health/database` | Database connectivity check |

---

## 📝 API Documentation with Examples

### 1. User Registration

**Endpoint:** `POST /api/auth/register`

**Request Body:**
```json
{
  "username": "johndoe",
  "email": "john@example.com",
  "password": "SecurePass@123",
  "role": "USER"
}
```

**Success Response (201 Created):**
```json
{
  "id": 1,
  "username": "johndoe",
  "email": "john@example.com",
  "role": "USER",
  "is_active": true,
  "created_at": "2026-02-05T10:30:00Z"
}
```

**Error Response (400 Bad Request):**
```json
{
  "status": "error",
  "message": "Email already registered",
  "code": 400
}
```

---

### 2. User Login

**Endpoint:** `POST /api/auth/login`

**Request Body:**
```json
{
  "username": "johndoe",
  "password": "SecurePass@123"
}
```

**Success Response (200 OK):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "username": "johndoe",
    "email": "john@example.com",
    "role": "USER"
  }
}
```

**Error Response (401 Unauthorized):**
```json
{
  "status": "error",
  "message": "Invalid credentials",
  "code": 401
}
```

---

### 3. Create Book (Admin Only)

**Endpoint:** `POST /api/books/create`

**Headers:**
```
Authorization: Bearer <your_jwt_token>
Content-Type: multipart/form-data
```

**Request (Form Data):**
```
- title: "The Great Gatsby"
- author: "F. Scott Fitzgerald"
- isbn: "978-0743273565"
- category_id: 3
- format: "HARD_COPY"
- description: "A classic American novel..."
- copies_total: 5
- publication_year: 1925
- publisher: "Scribner"
- cover_image: <file>
- pdf_file: <file> (optional)
- audio_file: <file> (optional)
```

**Success Response (201 Created):**
```json
{
  "id": 10,
  "title": "The Great Gatsby",
  "author": "F. Scott Fitzgerald",
  "isbn": "978-0743273565",
  "category_id": 3,
  "format": "HARD_COPY",
  "copies_total": 5,
  "copies_available": 5,
  "description": "A classic American novel...",
  "cover_image_path": "/media/book-covers/gatsby_cover.jpg",
  "publication_year": 1925,
  "publisher": "Scribner",
  "created_at": "2026-02-05T11:00:00Z"
}
```

---

### 4. List All Books (Paginated)

**Endpoint:** `GET /api/books/list?page=1&page_size=10&category=3`

**Query Parameters:**
- `page` (int): Page number (default: 1)
- `page_size` (int): Items per page (default: 10, max: 100)
- `category` (int): Filter by category ID
- `format` (string): Filter by format (HARD_COPY, E_BOOK, AUDIO_BOOK)
- `sort_by` (string): Sort field (title, author, created_at)

**Success Response (200 OK):**
```json
{
  "data": [
    {
      "id": 10,
      "title": "The Great Gatsby",
      "author": "F. Scott Fitzgerald",
      "isbn": "978-0743273565",
      "format": "HARD_COPY",
      "copies_available": 3,
      "copies_total": 5,
      "rating": 4.5,
      "cover_image_path": "/media/book-covers/gatsby_cover.jpg"
    },
    {
      "id": 11,
      "title": "To Kill a Mockingbird",
      "author": "Harper Lee",
      "isbn": "978-0061120084",
      "format": "E_BOOK",
      "copies_available": 10,
      "copies_total": 10,
      "rating": 4.8
    }
  ],
  "total": 245,
  "page": 1,
  "page_size": 10,
  "total_pages": 25
}
```

---

### 5. Get Book Details

**Endpoint:** `GET /api/books/{id}`

**URL:** `GET /api/books/10`

**Success Response (200 OK):**
```json
{
  "id": 10,
  "title": "The Great Gatsby",
  "author": "F. Scott Fitzgerald",
  "isbn": "978-0743273565",
  "category": {
    "id": 3,
    "name": "Classic Literature"
  },
  "format": "HARD_COPY",
  "description": "A classic American novel set in the Jazz Age...",
  "copies_total": 5,
  "copies_available": 3,
  "cover_image_path": "/media/book-covers/gatsby_cover.jpg",
  "pdf_path": null,
  "audio_path": null,
  "publication_year": 1925,
  "publisher": "Scribner",
  "rating": 4.5,
  "review_count": 12,
  "reviews": [
    {
      "id": 1,
      "user_id": 2,
      "rating": 5,
      "comment": "Excellent classic novel!",
      "created_at": "2026-02-01T08:00:00Z"
    }
  ],
  "created_at": "2026-02-05T11:00:00Z",
  "updated_at": "2026-02-05T11:00:00Z"
}
```

---

### 6. Request to Borrow a Book

**Endpoint:** `POST /api/borrows/request`

**Headers:**
```
Authorization: Bearer <your_jwt_token>
Content-Type: application/json
```

**Request Body:**
```json
{
  "book_id": 10,
  "days": 14
}
```

**Success Response (201 Created):**
```json
{
  "id": 5,
  "user_id": 1,
  "user": {
    "id": 1,
    "username": "johndoe"
  },
  "book_id": 10,
  "book": {
    "id": 10,
    "title": "The Great Gatsby"
  },
  "borrow_date": "2026-02-05",
  "due_date": "2026-02-19",
  "return_date": null,
  "status": "REQUESTED",
  "fine_amount": 0.00,
  "created_at": "2026-02-05T12:30:00Z"
}
```

**Error Response (400 Bad Request - No copies available):**
```json
{
  "status": "error",
  "message": "No copies of this book available",
  "code": 400
}
```

---

### 7. Get User's Active Loans

**Endpoint:** `GET /api/borrows/my-loans`

**Headers:**
```
Authorization: Bearer <your_jwt_token>
```

**Success Response (200 OK):**
```json
{
  "data": [
    {
      "id": 5,
      "book": {
        "id": 10,
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald"
      },
      "borrow_date": "2026-02-05",
      "due_date": "2026-02-19",
      "status": "ACTIVE",
      "days_remaining": 14,
      "is_overdue": false
    }
  ],
  "total_active": 1
}
```

---

### 8. Return a Book

**Endpoint:** `POST /api/borrows/{id}/return`

**Headers:**
```
Authorization: Bearer <your_jwt_token>
Content-Type: application/json
```

**URL:** `POST /api/borrows/5/return`

**Request Body (Optional):**
```json
{
  "condition": "good",
  "notes": "Book is in excellent condition"
}
```

**Success Response (200 OK):**
```json
{
  "id": 5,
  "book_id": 10,
  "user_id": 1,
  "borrow_date": "2026-02-05",
  "due_date": "2026-02-19",
  "return_date": "2026-02-18",
  "status": "RETURNED",
  "fine_amount": 0.00,
  "message": "Book returned successfully"
}
```

---

### 9. Submit Book Review

**Endpoint:** `POST /api/reviews/create`

**Headers:**
```
Authorization: Bearer <your_jwt_token>
Content-Type: application/json
```

**Request Body:**
```json
{
  "book_id": 10,
  "rating": 5,
  "comment": "Absolutely amazing book! A timeless classic that everyone should read."
}
```

**Success Response (201 Created):**
```json
{
  "id": 1,
  "user_id": 1,
  "book_id": 10,
  "rating": 5,
  "comment": "Absolutely amazing book! A timeless classic that everyone should read.",
  "created_at": "2026-02-05T13:45:00Z",
  "updated_at": "2026-02-05T13:45:00Z"
}
```

---

### 10. Make a Book Reservation

**Endpoint:** `POST /api/bookings/create`

**Headers:**
```
Authorization: Bearer <your_jwt_token>
Content-Type: application/json
```

**Request Body:**
```json
{
  "book_id": 12,
  "preferred_date": "2026-02-20"
}
```

**Success Response (201 Created):**
```json
{
  "id": 7,
  "user_id": 1,
  "book_id": 12,
  "booking_date": "2026-02-05",
  "preferred_date": "2026-02-20",
  "status": "PENDING",
  "message": "Book reservation created. You will be notified when the book is available."
}
```

---

## 🔐 Authentication & Authorization

### JWT Token Flow

```
1. User Registration/Login
        ↓
2. Server generates JWT token (access_token)
        ↓
3. Client stores token (localStorage/sessionStorage)
        ↓
4. Client sends token in Authorization header for protected routes
        ↓
5. Server validates token signature and expiration
        ↓
6. Request proceeds if valid, returns 401 if invalid/expired
        ↓
7. Client can use refresh endpoint to get new token
```

### Including JWT in Requests

**Option 1: Authorization Header (Recommended)**
```bash
curl -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  http://localhost:8000/api/books/list
```

**Option 2: Cookie (if configured)**
```bash
curl -b "access_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  http://localhost:8000/api/books/list
```

### Role-Based Access Control (RBAC)

**USER Role:**
- ✅ View books and details
- ✅ Request to borrow books
- ✅ Return borrowed books
- ✅ Make reservations
- ✅ Submit and edit reviews
- ✅ View own loan history

**ADMIN Role:**
- ✅ All USER permissions
- ✅ Create, edit, delete books
- ✅ Manage all user borrowing requests
- ✅ Approve/reject borrow requests
- ✅ View all users and their activities
- ✅ Generate reports
- ✅ Manage system settings

### Token Refresh Example

**Endpoint:** `POST /api/auth/refresh`

**Headers:**
```
Authorization: Bearer <expired_token>
```

**Success Response:**
```json
{
  "access_token": "new_eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

---

## 🛡️ Exception Handling

The API returns consistent error responses with detailed information.

### Standard Error Response Format

```json
{
  "status": "error",
  "message": "Detailed error explanation",
  "code": 400,
  "timestamp": "2026-02-05T14:00:00Z",
  "path": "/api/books/create"
}
```

### Common HTTP Status Codes

| Code | Status | Meaning |
|------|--------|---------|
| `200` | OK | Request successful |
| `201` | Created | Resource created successfully |
| `400` | Bad Request | Invalid request parameters |
| `401` | Unauthorized | Missing or invalid JWT token |
| `403` | Forbidden | Insufficient permissions (role-based) |
| `404` | Not Found | Resource does not exist |
| `409` | Conflict | Resource conflict (duplicate email, etc.) |
| `422` | Unprocessable Entity | Validation error in request body |
| `500` | Internal Server Error | Server error |
| `503` | Service Unavailable | Database/external service down |

### Validation Error Response

**Status:** `422 Unprocessable Entity`

```json
{
  "status": "error",
  "message": "Validation error",
  "code": 422,
  "details": [
    {
      "field": "email",
      "message": "Invalid email format",
      "type": "value_error.email"
    },
    {
      "field": "password",
      "message": "Password must be at least 8 characters",
      "type": "value_error.string.too_short"
    }
  ]
}
```

### Common Error Scenarios

**Duplicate Email/Username:**
```json
{
  "status": "error",
  "message": "Email already registered",
  "code": 409
}
```

**Invalid Credentials:**
```json
{
  "status": "error",
  "message": "Invalid username or password",
  "code": 401
}
```

**Book Not Found:**
```json
{
  "status": "error",
  "message": "Book with ID 999 not found",
  "code": 404
}
```

**Insufficient Permissions:**
```json
{
  "status": "error",
  "message": "Admin role required for this action",
  "code": 403
}
```

---

## 📋 Database Migrations

Alembic is used for version-controlled database schema management.

### Creating a Migration

```bash
# Generate migration file (auto-detect changes in models)
alembic revision --autogenerate -m "Add new column to books table"

# Manual migration
alembic revision -m "Custom migration description"
```

### Applying Migrations

```bash
# Apply all pending migrations
alembic upgrade head

# Apply specific migration
alembic upgrade <revision_id>

# Apply N migrations
alembic upgrade +2
```

### Reverting Migrations

```bash
# Revert to previous migration
alembic downgrade -1

# Revert to specific migration
alembic downgrade <revision_id>

# Revert all migrations
alembic downgrade base
```

### Viewing Migration History

```bash
# Show current database version
alembic current

# Show migration history
alembic history

# Show pending migrations
alembic upgrade head --sql
```

---

## 🧪 Testing

### Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_auth.py

# Run with coverage report
pytest --cov=app tests/

# Run tests in parallel
pytest -n auto
```

### Example Test File Structure

```python
# tests/test_books.py
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

class TestBookEndpoints:
    
    def test_list_books(self):
        response = client.get("/api/books/list")
        assert response.status_code == 200
        assert "data" in response.json()
    
    @pytest.mark.asyncio
    async def test_get_book_details(self):
        response = client.get("/api/books/1")
        assert response.status_code == 200
        assert response.json()["title"] is not None
```

---

## 📂 File Upload Configuration

### Supported File Types

| File Type | Extension | Max Size | Usage |
|-----------|-----------|----------|-------|
| Book Cover | jpg, jpeg, png | 5 MB | Book cover image |
| E-book | pdf | 50 MB | PDF documents |
| Audiobook | mp3 | 200 MB | Audio files |

### Upload Directory Structure

```
media/
├── book-covers/
│   ├── book_1_cover.jpg
│   ├── book_2_cover.png
│   └── ...
├── ebooks/
│   ├── book_1_ebook.pdf
│   ├── book_2_ebook.pdf
│   └── ...
└── audiobooks/
    ├── book_1_audio.mp3
    ├── book_2_audio.mp3
    └── ...
```

### File Upload Example

```python
# Using Python requests library
import requests

files = {
    'cover_image': open('gatsby_cover.jpg', 'rb'),
    'pdf_file': open('gatsby.pdf', 'rb'),
}

data = {
    'title': 'The Great Gatsby',
    'author': 'F. Scott Fitzgerald',
    'format': 'HARD_COPY',
}

headers = {
    'Authorization': 'Bearer <jwt_token>'
}

response = requests.post(
    'http://localhost:8000/api/books/create',
    files=files,
    data=data,
    headers=headers
)
```

---

## 🔧 Environment Variables

Complete list of environment variables used in the application:

```env
# ============================================
# DATABASE CONFIGURATION
# ============================================
MYSQL_URL=mysql+aiomysql://user:password@localhost:3306/database_name
DB_ECHO=False  # Set to True for SQL query logging

# ============================================
# JWT & SECURITY
# ============================================
SECRET_KEY=your_super_secret_key_minimum_32_characters_long
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
REFRESH_TOKEN_EXPIRE_DAYS=7

# ============================================
# APPLICATION SETTINGS
# ============================================
DEBUG=True  # Set to False in production
ENVIRONMENT=development  # development, staging, production
LOG_LEVEL=INFO  # DEBUG, INFO, WARNING, ERROR, CRITICAL
APP_NAME=Library Management System
APP_VERSION=1.0.0

# ============================================
# FILE UPLOAD
# ============================================
UPLOAD_DIR=./media
MAX_FILE_SIZE=10485760  # 10MB in bytes
MAX_PDF_SIZE=52428800   # 50MB for PDF files
MAX_AUDIO_SIZE=209715200  # 200MB for audio files
ALLOWED_EXTENSIONS=jpg,jpeg,png,pdf,mp3

# ============================================
# CORS CONFIGURATION
# ============================================
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173,http://127.0.0.1:3000
ALLOW_CREDENTIALS=True
ALLOW_METHODS=GET,POST,PUT,DELETE,OPTIONS
ALLOW_HEADERS=Content-Type,Authorization

# ============================================
# EMAIL CONFIGURATION (Optional)
# ============================================
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SENDER_EMAIL=noreply@library.com

# ============================================
# LOGGING
# ============================================
LOG_FILE=./logs/app.log
LOG_MAX_SIZE=10485760  # 10MB
LOG_BACKUP_COUNT=10

# ============================================
# RATE LIMITING
# ============================================
RATE_LIMIT_ENABLED=True
RATE_LIMIT_REQUESTS=100
RATE_LIMIT_WINDOW=60  # seconds

# ============================================
# PAGINATION
# ============================================
DEFAULT_PAGE_SIZE=10
MAX_PAGE_SIZE=100
```

---

## 🚀 Deployment

### Docker Deployment

**Dockerfile:**
```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Docker Compose:**
```bash
# Start services
docker-compose up -d

# View logs
docker-compose logs -f app

# Stop services
docker-compose down
```

### AWS Deployment

1. Push code to ECR
2. Create ECS task definition
3. Deploy to ECS/Fargate
4. Configure RDS MySQL database
5. Set up load balancer
6. Configure CloudWatch logging

### Heroku Deployment

```bash
# Login to Heroku
heroku login

# Create app
heroku create your-app-name

# Add MySQL addon
heroku addons:create jawsdb:kitefin

# Deploy
git push heroku main

# View logs
heroku logs --tail
```

---

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Workflow

```bash
# Install dev dependencies
pip install -r requirements-dev.txt

# Run tests before committing
pytest

# Format code
black app/

# Check code quality
flake8 app/

# Type checking
mypy app/
```

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

MIT License permits:
- ✅ Commercial use
- ✅ Modification
- ✅ Distribution
- ✅ Private use

Conditions:
- 📋 Include license and copyright notice
- 📋 State significant changes

---

## 👨‍💻 Author

**Tanzil Ahmed**
- GitHub: [@tanzil-def](https://github.com/tanzil-def)
- Email: tanzil@example.com
- Portfolio: [Your Portfolio Website]

**Project Repository:** [https://github.com/tanzil-def/LMSBS-Fastapi](https://github.com/tanzil-def/LMSBS-Fastapi)

---

## 🙏 Acknowledgments

- FastAPI Documentation
- SQLAlchemy Async Support
- Alembic Migration Tool
- JWT Authentication Best Practices
- Community Contributors

---

## 📞 Support

For support, issues, or questions:

1. **GitHub Issues:** Create an issue on the [GitHub repository](https://github.com/tanzil-def/LMSBS-Fastapi/issues)
2. **Email:** tanzil@example.com
3. **Documentation:** Check [API Documentation](#-api-endpoint-map)

---

## 🎯 Roadmap

- [ ] Add email notification system
- [ ] Implement fine calculation system
- [ ] Add book recommendation engine
- [ ] Create mobile app (React Native)
- [ ] Implement full-text search with Elasticsearch
- [ ] Add Redis caching layer
- [ ] Implement webhook integrations
- [ ] Create analytics dashboard

---

**Last Updated:** February 5, 2026

Developed with ❤️ by [Tanzil Ahmed](https://github.com/tanzil-def)