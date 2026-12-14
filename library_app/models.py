from pydantic import BaseModel, field_validator, ConfigDict, Field, ValidationError
from typing import ClassVar, Literal,Annotated

class Book(BaseModel):
    title: str
    isbn: str
    author: str
    pages: Annotated[int, Field(gt=0)]
    category: Literal["Fiction", "Science", "History"]
    is_available: bool = True

    model_config = ConfigDict(validate_assignment=True)

    @field_validator("title", "author")
    @classmethod
    def _not_empty(cls, v: str) -> str:
        if len(v.strip()) == 0:
            raise ValidationError("cannot be empty")
        return v

    @field_validator("isbn")
    @classmethod
    def _13_digits(cls, v: str) -> str:
        v = v.strip()
        if len(v) != 13 or not v.isdigit():
            raise ValidationError("ISBN must be exactly 13 digits")
        return v

    def __str__(self) -> str:
        return f"'{self.title}' by {self.author} ({self.isbn}) - {'Available' if self.is_available else 'Not Available'}"


class User(BaseModel):
    MAX_BOOKS: ClassVar[int] = 3

    user_id: str
    name: str
    borrowed_isbns: list[str] = []

    model_config = ConfigDict(validate_assignment=True)

    @field_validator("name", "user_id")
    @classmethod
    def _not_empty(cls, v: str) -> str:
        if len(v.strip()) == 0:
            raise ValidationError("cannot be empty")
        return v 

    def __str__(self) -> str:
        return f"User {self.name} (ID: {self.user_id}) has borrowed {len(self.borrowed_isbns)} books."   


class LibraryData(BaseModel): 
    books: list[Book] 
    users: list[User]


class LibraryError(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)