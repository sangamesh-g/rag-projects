import json
from pathlib import Path
from typing import List, Optional

from models.book import Book


DATA_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "books.json"
)


def load_books() -> List[Book]:
    """
    Load all books from storage.
    """
    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    return [Book(**book) for book in data]


def save_books(books: List[Book]) -> None:
    """
    Persist books to storage.
    """
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(
            [book.model_dump() for book in books],
            file,
            indent=2,
            ensure_ascii=False
        )


def add_book(book: Book) -> Book:
    """
    Add a new book.
    """
    books = load_books()

    if any(existing.id == book.id for existing in books):
        raise ValueError(
            f"Book with id '{book.id}' already exists."
        )

    books.append(book)
    save_books(books)

    return book


def get_book(book_id: str) -> Optional[Book]:
    """
    Retrieve a book by id.
    """
    books = load_books()

    return next(
        (book for book in books if book.id == book_id),
        None
    )


def search_books(query: str) -> List[Book]:
    """
    Search books by title, author, or genre.
    """
    query = query.lower().strip()

    books = load_books()

    return [
        book
        for book in books
        if query in book.title.lower()
        or query in book.author.lower()
        or query in book.genre.lower()
    ]


def update_rating(
    book_id: str,
    rating: int
) -> Book:
    """
    Update a book rating.
    """
    books = load_books()

    for book in books:
        if book.id == book_id:
            book.rating = rating
            save_books(books)
            return book

    raise ValueError(
        f"Book with id '{book_id}' not found."
    )


def delete_book(book_id: str) -> bool:
    """
    Delete a book by id.
    """
    books = load_books()

    filtered_books = [
        book
        for book in books
        if book.id != book_id
    ]

    if len(filtered_books) == len(books):
        return False

    save_books(filtered_books)
    return True


def get_all_books() -> List[Book]:
    """
    Return all books.
    """
    return load_books()