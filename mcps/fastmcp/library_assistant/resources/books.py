from typing import List

from models.book import Book
from storage.book_storage import get_all_books


def register_resources(mcp):
    """
    Register book resources.
    """

    @mcp.resource("resource://books/all")
    def all_books() -> List[Book]:
        """
        Return every book in the library.
        """
        return get_all_books()