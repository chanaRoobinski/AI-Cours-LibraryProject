from models import *

class Library:
    def __init__(self, library_data: LibraryData):
        self.data = library_data

    def add_book(self, book):
        if any(existing_book.isbn == book.isbn for existing_book in self.data.books):
            raise LibraryError("Book with this ISBN already exists")
        self.data.books.append(book)

    def add_user(self, user:User):
        if any(existing_user.user_id == user.user_id for existing_user in self.data.users):
            raise LibraryError("User with this ID already exists")
        self.data.users.append(user)


    def find_book(self, isbn):
        for book in self.data.books:
            if book.isbn == isbn:
                return book
        raise LibraryError("Book not found")

    def find_user(self, user_id):
        for user in self.data.users:
            if user.user_id == user_id:
                return user
        raise LibraryError("User not found")

    def borrow_book(self, user_id, isbn) -> Book:
        user = self.find_user(user_id)
        book = self.find_book(isbn)

        if not book.is_available:
            raise LibraryError("Book is not available for borrowing")

        if len(user.borrowed_isbns) >= User.MAX_BOOKS:
            raise LibraryError("User has reached the maximum number of borrowed books")

        book.is_available = False
        user.borrowed_isbns.append(book.isbn)
        return book

    def return_book(self, user_id, isbn) -> Book:
        user = self.find_user(user_id)
        book = self.find_book(isbn)

        if isbn not in user.borrowed_isbns:
            raise LibraryError("This book was not borrowed by the user")

        book.is_available = True
        user.borrowed_isbns.remove(book.isbn)
        return book

    def list_available_books(self) -> list[Book]:
        return [book for book in self.data.books if book.is_available]

    def search_books(self, keyword) -> list[Book]:
        keyword = keyword.strip().lower() if keyword else ""
        if not keyword:
            raise LibraryError("Search keyword cannot be empty")
        return [book for book in self.data.books if keyword in book.title.lower() or keyword in book.author.lower()]
