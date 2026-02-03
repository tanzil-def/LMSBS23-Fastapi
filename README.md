# 📚 Library Management System (LMS) - Professional Backend

An industry-level, high-performance Library Management System backend built with **FastAPI**, **Asynchronous SQLAlchemy**, and **MySQL**.

## 🚀 Key Features
- **Modern Architecture:** Fully asynchronous codebase for performance under load.
- **Security First:** JWT-based authentication with role-based access control (RBAC).
- **Data Integrity:** Normalized MySQL schema with Alembic for version-controlled migrations.
- **Developer Friendly:** Comprehensive Swagger/OpenAPI documentation and centralized error handling.
- **Multimedia Support:** Support for covers, E-books (PDF), and Audio Books (MP3).

---

## 🛠️ Tech Stack
- **Framework:** FastAPI
- **Database:** MySQL (Async driver: aiomysql)
- **ORM:** SQLAlchemy 2.0+
- **Migrations:** Alembic
- **Validation:** Pydantic V2
- **Auth:** JWT (Jose)

---

## 🗄️ Database Design & Schema

The system uses a highly normalized relational database design to ensure data integrity and scalability.

### Entity Relationship Overview
- **Users** can **Borrow** many books, make **Bookings**, and write **Reviews**.
- **Books** belong to a **Category** and can be **Borrowed**, **Booked**, or **Reviewed**.
- **Borrow** and **Booking** act as transaction tables linking **Users** and **Books**.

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

#### 3. `categories`
| Column | Type | Description |
| :--- | :--- | :--- |
| `id` | INT (PK) | Unique category identifier |
| `name` | VARCHAR(100)| Unique category name (e.g., Fiction) |
| `description`| VARCHAR(255)| Brief overview |

#### 4. `borrows` (Transactions)
| Column | Type | Description |
| :--- | :--- | :--- |
| `id` | INT (PK) | Unique transaction ID |
| `user_id` | INT (FK) | Reference to `users.id` |
| `book_id` | INT (FK) | Reference to `books.id` |
| `borrow_date`| DATE | Date issued |
| `due_date` | DATE | Expected return date |
| `status` | ENUM | REQUESTED, ACTIVE, RETURNED, etc. |

#### 5. `bookings` (Reservations)
| Column | Type | Description |
| :--- | :--- | :--- |
| `id` | INT (PK) | Unique booking ID |
| `user_id` | INT (FK) | Reference to `users.id` |
| `book_id` | INT (FK) | Reference to `books.id` |
| `status` | ENUM | PENDING, FULFILLED, CANCELLED |

#### 6. `reviews`
| Column | Type | Description |
| :--- | :--- | :--- |
| `id` | INT (PK) | Unique review ID |
| `user_id` | INT (FK) | Reference to `users.id` |
| `book_id` | INT (FK) | Reference to `books.id` |
| `rating` | INT | Star rating (1-5) |
| `comment` | TEXT | Review content |

#### 7. `donation_requests`
| Column | Type | Description |
| :--- | :--- | :--- |
| `id` | INT (PK) | Unique donation ID |
| `user_id` | INT (FK) | Reference to `users.id` |
| `book_title`| VARCHAR(255)| Title of donated book |
| `status` | ENUM | PENDING, ACCEPTED, REJECTED |

---

## ⚙️ Setup Instructions

### 1. Prerequisites
- Python 3.9+
- MySQL Server 8.0+

### 2. Clone and Install
```bash
git clone <repository-url>
cd LMSBS-Fastapi
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### 3. Environment Configuration
Create a `.env` file in the root directory:
```env
MYSQL_URL=mysql+aiomysql://user:password@localhost:port/library
SECRET_KEY=your_very_secure_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

### 4. Database Setup (Alembic)
Run the following commands to initialize your database schema:
```bash
# Initialize database with latest schema
alembic upgrade head
```

### 5. Start the Server
```bash
uvicorn app.main:app --reload
```
Access the API at: `http://127.0.0.1:8000`
Swagger UI: `http://127.0.0.1:8000/docs`

---

## 🗺️ API Endpoint Map

### Authentication
| Method | Path | Description |
| :--- | :--- | :--- |
| POST | `/api/auth/register` | Register a new user/student |
| POST | `/api/auth/login` | Authenticate and get JWT token |

### Book Management
| Method | Path | Description |
| :--- | :--- | :--- |
| GET | `/api/book/list` | List all books |
| GET | `/api/book/retrieve/{id}` | Get book details |
| POST | `/api/book/create` | Add a new book (Admin Only) |
| PUT | `/api/book/edit/{id}` | Update book details (Admin Only) |
| DELETE| `/api/book/delete/{id}` | Remove a book (Admin Only) |

### Borrowing System
| Method | Path | Description |
| :--- | :--- | :--- |
| POST | `/api/borrow/request` | Request to borrow a book |
| POST | `/api/borrow/return/{book_id}`| Return a borrowed book |
| POST | `/api/borrow/accept/{u_id}/{b_id}` | Accept borrow request (Admin) |

---

## 📝 Example JSON Payloads

### 1. Login
**Request:** `POST /api/auth/login`
```json
{
  "username": "tanzil",
  "password": "password123"
}
```
**Response:** `200 OK`
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "id": 1,
  "username": "tanzil",
  "email": "tanzil@example.com",
  "role": "admin"
}
```

### 2. Add Book (Admin)
**Request:** `POST /api/book/create` (Multipart/Form-Data)
```json
{
  "title": "The Great Gatsby",
  "author": "F. Scott Fitzgerald",
  "category_id": 1,
  "format": "HARD_COPY",
  "copies_total": 5,
  "copies_available": 5
}
```

### 3. Issue Book (Borrow Request)
**Request:** `POST /api/borrow/request`
```json
{
  "book_id": 10,
  "days": 14
}
```
**Response:** `200 OK`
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
All errors follow a standard format:
```json
{
  "status": "error",
  "message": "Specific error message here",
  "code": 404
}
```
This allows frontend applications to handle errors predictably.

---

Designed with ❤️ for modern library operations.
