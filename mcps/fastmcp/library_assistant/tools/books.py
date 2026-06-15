from typing import List

from models.book import Book
from storage.book_storage import (
    add_book as add_book_to_storage,
    delete_book as delete_book_from_storage,
    get_book as get_book_from_storage,
    search_books as search_books_in_storage,
    update_rating as update_rating_in_storage
)

# here passing mcp instance as parameter to register tools just by calling this function
def register_tools(mcp):
    """
    Register all book-related tools.
    """

    @mcp.tool()
    def add_book(book: Book) -> Book:
        """
        Add a new book to the library.

        Args:
            book: Complete book information.

        Returns:
            The newly added book.
        """
        return add_book_to_storage(book)

    @mcp.tool()
    def get_book(book_id: str) -> Book:
        """
        Retrieve a book by its unique id.

        Args:
            book_id: Book identifier.

        Returns:
            Matching book.
        """
        book = get_book_from_storage(book_id)

        if not book:
            raise ValueError(
                f"Book '{book_id}' not found."
            )

        return book

    @mcp.tool()
    def search_books(query: str) -> List[Book]:
        """
        Search books by title, author, or genre.

        Args:
            query: Search text.

        Returns:
            Matching books.
        """
        return search_books_in_storage(query)

    @mcp.tool()
    def update_rating(
        book_id: str,
        rating: int
    ) -> Book:
        """
        Update a book rating.

        Args:
            book_id: Book identifier.
            rating: Rating between 1 and 5.

        Returns:
            Updated book.
        """
        return update_rating_in_storage(
            book_id=book_id,
            rating=rating
        )

    @mcp.tool()
    def delete_book(book_id: str) -> str:
        """
        Delete a book from the library.

        Args:
            book_id: Book identifier.

        Returns:
            Status message.
        """
        deleted = delete_book_from_storage(book_id)

        if not deleted:
            raise ValueError(
                f"Book '{book_id}' not found."
            )

        return f"Book '{book_id}' deleted successfully."