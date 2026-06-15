from pydantic import BaseModel, Field


class Book(BaseModel):
    """
    Represents a book in the personal library.
    """

    id: str = Field(..., description="Unique identifier for the book")
    title: str = Field(..., min_length=1, description="Book title")
    author: str = Field(..., min_length=1, description="Book author")
    genre: str = Field(..., min_length=1, description="Book genre")
    rating: int = Field(
        ...,
        ge=1,
        le=5,
        description="Book rating between 1 and 5"
    )