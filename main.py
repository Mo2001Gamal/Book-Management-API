from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# Database
# =========================

DATABASE_URL = "sqlite:///./books.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


class BookDB(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    author = Column(String)
    price = Column(Float)


Base.metadata.create_all(bind=engine)

# =========================
# Pydantic Schema
# =========================

class Book(BaseModel):
    id: int
    title: str
    author: str
    price: float


# =========================
# Routes
# =========================

@app.get("/")
def home():
    return {"message": "Welcome to Book Management API"}


@app.get("/books")
def get_books():

    db = SessionLocal()

    books = db.query(BookDB).all()

    result = []

    for book in books:
        result.append({
            "id": book.id,
            "title": book.title,
            "author": book.author,
            "price": book.price
        })

    db.close()

    return result


@app.get("/books/{book_id}")
def get_book(book_id: int):

    db = SessionLocal()

    book = db.query(BookDB).filter(
        BookDB.id == book_id
    ).first()

    db.close()

    if not book:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    return {
        "id": book.id,
        "title": book.title,
        "author": book.author,
        "price": book.price
    }


@app.post("/books")
def add_book(book: Book):

    db = SessionLocal()

    existing = db.query(BookDB).filter(
        BookDB.id == book.id
    ).first()

    if existing:
        db.close()

        raise HTTPException(
            status_code=400,
            detail="Book ID already exists"
        )

    new_book = BookDB(
        id=book.id,
        title=book.title,
        author=book.author,
        price=book.price
    )

    db.add(new_book)
    db.commit()

    db.close()

    return {
        "message": "Book added successfully"
    }


@app.put("/books/{book_id}")
def update_book(book_id: int, updated_book: Book):

    db = SessionLocal()

    book = db.query(BookDB).filter(
        BookDB.id == book_id
    ).first()

    if not book:
        db.close()

        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    book.title = updated_book.title
    book.author = updated_book.author
    book.price = updated_book.price

    db.commit()

    db.close()

    return {
        "message": "Book updated successfully"
    }


@app.delete("/books/{book_id}")
def delete_book(book_id: int):

    db = SessionLocal()

    book = db.query(BookDB).filter(
        BookDB.id == book_id
    ).first()

    if not book:
        db.close()

        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    db.delete(book)
    db.commit()

    db.close()

    return {
        "message": "Book deleted successfully"
    }


@app.get("/search")
def search_books(title: str):

    db = SessionLocal()

    books = db.query(BookDB).all()

    result = []

    for book in books:
        if title.lower() in book.title.lower():
            result.append({
                "id": book.id,
                "title": book.title,
                "author": book.author,
                "price": book.price
            })

    db.close()

    return result