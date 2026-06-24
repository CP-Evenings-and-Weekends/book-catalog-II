# your Book class goes here
# start by copying in your Book class from the previous Book Catalog assignment,
# then extend it with the new methods and class variable

class Book:
    checked_out_books =[]

    def __init__(self, title, author, page_count, genre):
        self.title = title
        self.author = author
        self.page_count = page_count
        self.genre = genre
        self.borrower = None
    def describe(self):
        print(f'"{self.title}" by {self.author} - {self.page_count} pages ({self.genre})')

    def check_out(self, borrower):
        if self.borrower is not None:
            print (f"{self.title} is already checked out by {self.borrower}")
        else:
            self.borrower = borrower
            Book.checked_out_books.append(self.title)
        
    def return_book(self):
        self.borrower=None
        Book.checked_out_books.remove(self.title)
        print (f'{self.title} has been returned')


    @classmethod
    def currently_checked_out(cls):
        return cls.checked_out_books
    
    def who_has_it(self):
        return self.borrower
    

book1 = Book("Nineteen Eighty-Four", "George Orwell", 328, "fiction")
book2 = Book("The Alchemist", "Paulo Coelho", 208, "fiction")
book3 = Book("Educated", "Tara Westover", 352, "non-fiction")
book4 = Book("Atomic Habits", "James Clear", 320, "self-help")

book1.describe()
book2.describe()
book3.describe()
book4.describe()

book1.check_out("Su")
book2.check_out("Adam")
print(Book.checked_out_books)

book1.return_book()
print(Book.checked_out_books)

book1.check_out("Su")
book1.check_out("Kale")

print(Book.currently_checked_out())
print(book1.who_has_it())
print(book3.who_has_it())