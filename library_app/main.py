from storage import load_data, save_data
from library import Library
from models import LibraryData, Book, User, LibraryError
from pydantic import ValidationError

def load_library_data() -> LibraryData:
    try:
        return load_data("library.json")
    except ValueError as e:
        return None
    

def save_library_data(library_data: LibraryData) -> bool:
    try:
        save_data(library_data, "library.json")
        return True
    except Exception as e:
        print(f"Error saving library data: {e}")
        return False

def add_book(library: Library):
    raw:dict = {}
    raw["title"] = input("Enter book title: ")
    raw["isbn"] = input("Enter book ISBN (13 digits): ")
    raw["author"] = input("Enter book author: ")
    raw["pages"] = input("Enter number of pages: ")
    raw["category"] = input("Enter book category (Fiction, Science, History): ")

    try:
        new_book = Book.model_validate(raw)
        library.add_book(new_book)
        print(f"Book '{new_book.title}' added successfully.")
    except ValidationError as e:
        print(f"Error adding book: {e}")
    except LibraryError as e:
        print(f"Library error: {e.message}")

def add_user(library: Library):
    raw:dict = {}
    raw["user_id"] = input("Enter user ID: ")
    raw["name"] = input("Enter user name: ")

    try:
        new_user = User.model_validate(raw)
        library.add_user(new_user)
        print(f"User '{new_user.name}' added successfully.")
    except ValidationError as e:
        print(f"Error adding user: {e}")
    except LibraryError as e:
        print(f"Library error: {e.message}")

def borrow_book(library: Library):
    user_id = input("Enter user ID: ")
    isbn = input("Enter book ISBN: ")

    try:
        borrowed_book = library.borrow_book(user_id, isbn)
        print(f"Book '{borrowed_book.title}' borrowed successfully by user '{user_id}'.")
    except LibraryError as e:
        print(f"Library error: {e.message}")

def return_book(library: Library):
    user_id = input("Enter user ID: ")
    isbn = input("Enter book ISBN: ")
    try:
        returned_book = library.return_book(user_id, isbn)
        print(f"Book '{returned_book.title}' returned successfully by user '{user_id}'.")
    except LibraryError as e:
        print(f"Library error: {e.message}")

def show_available_books(library: Library):
    available_books = library.list_available_books()
    if available_books:
        print("Available Books:")
        for book in available_books:
            print(f" - {book.title} by {book.author}")
    else:
        print("No books available.")

def search_books(library: Library):
    keyword = input("Enter a keyword to search for books: ")
    try:
        found_books = library.search_books(keyword)
        if found_books:
            print("Found Books:")
            for book in found_books:
                print(f" - {book.title} by {book.author}")
        else:
            print("No books found with that keyword.")
    except LibraryError as e:
        print(f"Library error: {e.message}")

def menu(library: Library):
    print("Welcome to the Library Management System!\nenter the number corresponding to your choice:")

    choice = None
    while choice != "7":
        print("1. Add Book\n2. Add User\n3. Borrow Book\n4. Return Book\n5. Show Available Books\n6. Search Books\n7. Save & Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
        # ask for book info and add book
            add_book(library)
        elif choice == "2":
        # ask for user info and add user
            add_user(library)
        elif choice == "3":
            borrow_book(library)
        elif choice == "4":
            return_book(library)
        elif choice == "5":
            show_available_books(library)
        elif choice == "6":
            search_books(library)
        elif choice == "7":
        # save data and exit
            if save_library_data(library.data):
                print("Data saved. Exiting...")
                return
            choice = None  # save failed - stay in the menu so data is not lost
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    library_data = load_library_data()
    if library_data is None:
        print("Failed to load library data. Exiting...")
        exit(1)
    library = Library(library_data)
    menu(library)