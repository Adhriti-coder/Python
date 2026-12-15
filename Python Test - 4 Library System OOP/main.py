class Book:
    def __init__(self, title, author, is_borrowed=False):
        self.title = title
        self.author = author
        self.is_borrowed = False
    def borrow(self):
        if self.is_borrowed:
            print("The book is unavailable")
        else:
            print("It is available")
            self.is_borrowed = True
        
    def return_book(self):
        self.is_borrowed = False
        print("The book is returned")
book1 = Book("Harry Potter", "J.K. Rowling")
book2 = Book("Adventures of Tom Sawyer", "Mark Twain")
book3 = Book("Alice in Wonderland", "Lewis Carrol")

print("=== LIBRARY SYSTEM ===")
print()
print("=== Borrow test ===")
book1.borrow()
book2.borrow()
book1.borrow()
print()
print("=== Returning test ===")
book3.borrow()
book3.borrow()
book3.return_book()
print("="*25)