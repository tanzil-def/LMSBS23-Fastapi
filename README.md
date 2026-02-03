# 📚 Library Management System (LMS) - Professional Backend

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy)](https://www.sqlalchemy.org/)
[![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)](https://www.mysql.com/)
[![JWT](https://img.shields.io/badge/JWT-black?style=for-the-badge&logo=JSON%20web%20tokens)](https://jwt.io/)

An industry-level, high-performance Library Management System backend built with **FastAPI**, **Asynchronous SQLAlchemy (2.0+)**, and **MySQL**. Designed for scalability, security, and visual clarity in API documentation.

---

## � Table of Contents
- [�🚀 Key Features](#-key-features)
- [🛠️ Tech Stack](#️-tech-stack)
- [🗄️ Database Design & Schema](#️-database-design--schema)
- [📁 Project Structure](#-project-structure)
- [⚙️ Setup Instructions](#️-setup-instructions)
- [🗺️ API Endpoint Map](#️-api-endpoint-map)
- [📝 Example JSON Payloads](#-example-json-payloads)
- [🛡️ Exception Handling](#️-exception-handling)

---

## 🚀 Key Features
- **Modern Architecture:** Fully asynchronous codebase using `aiomysql` and `AsyncSession`.
- **Security First:** JWT-based authentication with role-based access control (RBAC).
- **Data Integrity:** Normalized MySQL schema with Alembic version-controlled migrations.
- **Developer Friendly:** Enhanced Swagger/OpenAPI documentation with examples.
- **Multimedia Support:** Native support for Book Covers (Images), E-books (PDF), and Audio Books (MP3).
- **CORS Enabled:** Ready for frontend integration (React, Vue, Vite, etc.).

---

## 🛠️ Tech Stack
- **Framework:** FastAPI (Python 3.12+)
- **Database:** MySQL 8.0
- **ORM:** SQLAlchemy 2.0 (Asynchronous)
- **Migrations:** Alembic
- **Validation:** Pydantic V2
- **Auth:** JWT (Jose) & Passlib (Bcrypt)

---

## 🗄️ Database Design & Schema

The system uses a highly normalized relational database design to ensure data integrity and scalability.

### Entity Relationship Overview
- **Users:** Store credentials and profiles. Linked to transactions.
- **Books:** Store inventory details (title, author, copies) and multimedia paths.
- **Borrows:** Track current and historical book loans.
- **Bookings:** Manage reservations for books currently out of stock.
- **Reviews:** User-generated ratings and feedback.

### Tables Schema Details

#### 1. `users`
| Column | Type | Description |
| :--- | :--- | :--- |
| `id` | INT (PK) | Unique user identifier |
| `username` | VARCHAR(50)| Unique login name |
| `email` | VARCHAR(255)| Unique contact email |
| `password` | VARCHAR(255)| Hashed password |
| `role` | ENUM | ADMIN or USER |
| `is_active` | BOOLEAN | Account status |

#### 2. `books`
| Column | Type | Description |
| :--- | :--- | :--- |
| `id` | INT (PK) | Unique book identifier |
| `title` | VARCHAR(200)| Book title |
| `author` | VARCHAR(100)| Author name |
| `category_id`| INT (FK) | Reference to `categories.id` |
| `format` | ENUM | HARD_COPY, E_BOOK, AUDIO_BOOK |
| `copies_total`| INT | Total inventory count |
| `copies_available`| INT | Current stock available |

#### 3. `borrows` (Transactions)
| Column | Type | Description |
| :--- | :--- | :--- |
| `id` | INT (PK) | Unique transaction ID |
| `user_id` | INT (FK) | Reference to `users.id` |
| `book_id` | INT (FK) | Reference to `books.id` |
| `borrow_date`| DATE | Date issued |
| `due_date` | DATE | Expected return date |
| `status` | ENUM | REQUESTED, ACTIVE, RETURNED, etc. |

---

## 📁 Project Structure
```text
LMSBS-Fastapi/
├── alembic/              # Database migration scripts
├── app/
│   ├── core/             # Database config, auth settings, exceptions
│   ├── crud/             # Async database operations (Logic)
│   ├── models/           # SQLAlchemy models
│   ├── schemas/          # Pydantic V2 schemas (Validation)
│   ├── routers/          # API Route handlers (Controllers)
│   ├── dependencies.py   # Shared dependencies (Auth)
│   └── main.py           # App entry point & configuration
├── media/                # Uploaded covers, PDFs, and Audio
├── .env                  # Environment secrets
├── requirements.txt      # Project dependencies
└── README.md             # Project documentation
```

---

## ⚙️ Setup Instructions

### 1. Prerequisites
- Python 3.9+ installed.
- MySQL Server running.

### 2. Installation
```bash
# Clone the repository
git clone <repository-url>
cd LMSBS-Fastapi

# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate  # Windows

# Install required packages
pip install -r requirements.txt
```

### 3. Environment Setup
Create a `.env` file in the project root:
```env
MYSQL_URL=mysql+aiomysql://tanzil:password@localhost:3306/library
SECRET_KEY=your_super_secret_key_change_me
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

### 4. Database Initialization
```bash
# Run migrations to create tables
alembic upgrade head
```

### 5. Running the Application
```bash
# Start the server with hot-reload
uvicorn app.main:app --reload
```
- **API Base:** `http://127.0.0.1:8000`
- **Interactive Docs:** `http://127.0.0.1:8000/docs`

---

## 🗺️ API Endpoint Map

### 🔑 Authentication
| Method | Path | Description |
| :--- | :--- | :--- |
| POST | `/api/auth/register` | Register a new user/student |
| POST | `/api/auth/login` | Authenticate and get JWT token |

### 📖 Book Management
| Method | Path | Description |
| :--- | :--- | :--- |
| GET | `/api/book/list` | List all books |
| GET | `/api/book/retrieve/{id}`| Get specific book details |
| POST | `/api/book/create` | [ADMIN] Upload new book & files |
| PUT | `/api/book/edit/{id}` | [ADMIN] Update book info |
| DELETE| `/api/book/delete/{id}` | [ADMIN] Remove book |

### 🔄 Borrowing System
| Method | Path | Description |
| :--- | :--- | :--- |
| POST | `/api/borrow/request` | User requests a book |
| POST | `/api/borrow/return/{id}`| Process return of book |
| POST | `/api/borrow/accept/{u}/{b}`| [ADMIN] Approve request |

---

## 📝 Example JSON Payloads

### 1. Issue Book (Borrow Request)
**URL:** `POST /api/borrow/request`
**Payload:**
```json
{
  "book_id": 10,
  "days": 14
}
```
**Success Response:** `200 OK`
```json
{
  "id": 5,
  "user_id": 1,
  "book_id": 10,
  "borrow_date": "2026-02-03",
  "due_date": "2026-02-17",
  "status": "REQUESTED"
}
```

---

## 🛡️ Exception Handling
Errors are returned in a consistent JSON format:
```json
{
  "status": "error",
  "message": "Detailed error explanation",
  "code": 401
}
```

---

Developed with ❤️ 
