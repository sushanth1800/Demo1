class Library:
    def __init__(self):
        self.book=[]
    def add_book(self,book):
        self.book.append(book)
    def display_books(self):
        print("Books in the library:")
        for book in self.book:
            print(book)
l=Library()
l.add_book("Python Programming")
l.add_book("Data Structures")
l.add_book("Algorithms")
l.display_books()