#  Homework
"""
1. Create a class Book with title, author and price attributes.
2. Demostrate encapsulation by protecting the price attribuate.
3. Use inheritance to create an EBook subclass.
"""

# ---------- Create a class Book ---------
class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self._price = None
        self.price = price

# ---------- Encapsulation ----------
    @property
    def price(self):
        return self._price
    
    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative")
        self._price = value

    def display_info(self):
        return f"'{self.title}' by {self.author} - ${self.price:.2f}"

# --------- Inheritance ----------
class EBook(Book):
    def __init__(self, title, author, price, file_size_mb, file_format = "PDF"):
        super().__init__(title, author, price)
        self.file_size_mb = file_size_mb
        self.file_format = file_format

    def display_info(self):
        base = super().display_info()
        return f"{base} [EBook: {self.file_format}, {self.file_size_mb} MB]"

# -------- Demostration ---------
if __name__ == "__main__":
    book = Book("English Vocabulary", "McCarthy", 25.50)
    print(book.display_info())

    # Reading the price throught the getter
    print("Current price:", book.price)

    # Changing the price through the setter 
    book.price = 31
    print("New price:", book.price)

    # Trying an invalid price (protected by the setter)
    try:
        book.price = -10
    except ValueError as e:
        print("Error:", e)

    print()

    ebook = EBook("Python For Data Science", "John Smith", 22, 5.5)
    print(ebook.display_info())
    print("EBook is also a Book?", isinstance(ebook, Book))