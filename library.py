# book class that contains the book title and the book author
class Book:

    def __init__(self,key,title,author):
        self.key = key
        self.title = title
        self.author = author

    def __str__(self):
        return self.title + " by " + self.author


# the user library
class Library:
    def __init__(self):
        self.availlable_books = []

    def add_book(self,book):
        self.availlable_books.append(book)

    def borrow_book(self,book):
            if book in self.availlable_books:
                self.availlable_books.remove(book)
                return f'you borrowed the book {book}'
            else:
                print('Sorry!, we don\'t have this book')

    def __str__(self):
        return f'this library have {len(self.availlable_books)} book'



