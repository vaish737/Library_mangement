

from books.book import Book
from users.user import User


class Library:

    FINE_PER_DAY = 5

    def __init__(self):
        self.books = {}
        self.users = {}

    # _______Library Operation______

    def add_book(self):
        book_id = int(input("Enter the book id"))
        title = input("Title")
        author = input("Author")
        copies = int(input("Copies"))
        if book_id in self.books:
            self.books[book_id].copies+=copies
        self.books[book_id]=Book(book_id,title,author,copies)
        print("Book added successfully")

    def remove_book(self):
        book_id=int(input("Book ID to remove"))
        if book_id not in self.books:
            print("Book not found")
            return
        if self.books[book_id].copies<=0:
            print("No copies are available to remove")
        self.books[book_id].copies-=1
        if self.books[book_id].copies==0:
            print("Book is no w unavailable ")

    def display_books(self):
        if not self.books:
            print("No Books available")
            return
        print("\n Available books")
        for book in self.books.values():
            print(f"Book_id:{book.book_id} Title:{book.title} Author:{book.author} Copies:{book.copies}")

    # ________User Operation______

    def add_user(self):
        id=int(input("Enter users id"))
        user_name=input("Enter the name")
        self.users[id]=User(id,user_name)
        print("User registered successfully")

    def borrow_book(self):
        id=int(input("Enter your users id"))
        book_id=int(input("Enter the booki_d id"))

        if book_id not in self.books:
            print("Book is not available")
            return
        if self.books[book_id].copies<=0:
            print("No copies available")
            return
        self.books[book_id].copies-=1
        self.users[id].borrowed_books[book_id]=0
        print("Book borrowed succesfully")

    def return_book(self):
       id=int(input("User ID"))
       book_id=int(input("Book ID"))
       days=int(input("Days borrwed"))

       fine=0
       if days>14:
           fine=(days-14)*self.FINE_PER_DAY

       self.books[book_id].copies+=1
       self.users[id].borrowed_books.pop(book_id)
       print("Book returned")
       print("Fine to pay",fine)