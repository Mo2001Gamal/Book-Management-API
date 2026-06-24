# 📚 Book Management API

A simple Full-Stack Book Management System built with FastAPI, SQLite, SQLAlchemy, HTML, and Tailwind CSS.

## 🚀 Features

- View all books
- Add a new book
- Update existing books
- Delete books
- Search books by title
- SQLite database for persistent storage
- Swagger API Documentation
- Simple Frontend UI using HTML & Tailwind CSS

---

## 🛠️ Technologies Used

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- HTML
- Tailwind CSS

---

## 📂 Project Structure

```text
Book-Management-API/
│
├── main.py
├── index.html
├── books.db
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Mo2001Gamal/Book-Management-API.git
```

### 2. Navigate to the project

```bash
cd Book-Management-API
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
uvicorn main:app --reload --port 8001
```

---

## 📖 API Documentation

After running the server, open:

```text
http://127.0.0.1:8001/docs
```

---

## 🔗 API Endpoints

### Get All Books

```http
GET /books
```

### Get Book By ID

```http
GET /books/{id}
```

### Add Book

```http
POST /books
```

### Update Book

```http
PUT /books/{id}
```

### Delete Book

```http
DELETE /books/{id}
```

### Search Books

```http
GET /search?title=python
```

---

## 💻 Frontend

Open:

```text
index.html
```

or run it using Live Server in VS Code.

---

## 👨‍💻 Author

Mohamed Gamal

GitHub:
https://github.com/Mo2001Gamal