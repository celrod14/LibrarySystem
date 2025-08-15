class Library:

    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def list_books(self):
        for book in self.books:
            print(book)

    def borrow_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():  # Compare titles
                if book.availability:
                    book.availability = False
                    print(f"You have borrowed '{book.title}'.")
                else:
                    print(f"'{book.title}' is already checked out.")
                return
        print(f"No book titled '{title}' found in the library.")

    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():  # Compare titles
                if not book.availability:
                    book.availability = True
                    print(f"You have returned '{book.title}'.")
                else:
                    print(f"'{book.title}' was not checked out. No return necessary.")
                return
        print(f"No book titled '{title}' found in the library.")
