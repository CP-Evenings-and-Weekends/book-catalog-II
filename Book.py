print("")

class Book:

    total_books = 0             # class attribute
    unavailable_books = {}      # Req 4, {title: borrower}

    def __init__(self, title, author, page_count, genre):
        self.title = title
        self.author = author
        self.page_count = page_count
        self.genre = genre
        Book.total_books += 1   # increments for every book
        # 'total_books' is a CLASS attribute, shared by everyone
        # 'Book.total_books' updates the one shared value directly vice accidentally creating a private copy on each object
        self.borrower = None    # Req 3, not checked out yet

    def describe(self):
        print(f'"{self.title}" by {self.author} - {self.page_count} pages ({self.genre})\n')

    def check_out(self, borrower):  # Req 1
        if self.borrower is not None:
            print(f'"{self.title}" is already checked out by {self.borrower}.')
        else:
            self.borrower = borrower
            Book.unavailable_books[self.title] = borrower

    def return_book(self):            # Req 2
        self.borrower = None
        del Book.unavailable_books[self.title]

    @classmethod
    def currently_checked_out(cls):
        return cls.unavailable_books

    def who_has_it(self):
        return self.borrower

book1 = Book("Dungeon Crawler Carl", "Matt Dinniman", 446, "sci-fi/fantasy")
book1.describe()

book2 = Book("Pride and Prejudice", "Jane Austen", 400, "horror/satire")
book2.describe()

book3 = Book("Atomic Habits", "James Clear", 320, "self-help")
book3.describe()

book4 = Book("From Socrates to Sartre", "T.Z. Lavine", 448, "philosophy/history")
book4.describe()

print(f"    Library's Book Total: {Book.total_books} books\n")

# Test Cases
print("No books checked out yet.\n")
print(f'    Updated Dictionary: {Book.unavailable_books}\n')

book1.check_out("Daniel Moreno")
book3.check_out("Susan Drake")
print(f'After "{book1.title}" and "{book3.title}" are checked out:\n')
print(f'    "{book1.title}" is checked out by {book1.borrower}.\n')
print(f'    "{book3.title}" is checked out by {book3.borrower}.\n')

book1.return_book()
print(f'After "{book1.title}" is returned:\n')
print(f'    Updated Dictionary: {Book.unavailable_books}\n')

print(f'"{book1.title}" borrower: {book1.borrower}\n')
print(f'"{book3.title}" borrower: {book3.borrower}\n')



### Things to think about:

# What's the difference between modifying `self.something` vs `Book.something`?
  # self.something writes to one book only — the specific instance it's called on
  # Book.something writes to the shared value — every book sees the change, because there's only one of it

# If two `Book` instances both touch the same class variable, what happens?  Why?
  # They're both touching the same thing, not separate copies
  # So both changes land on the same shared variable
  # One instance's update is visible through every other instance too

# What should `check_out` do if the book is already checked out?
  # It shouldn't let a new person check it out
  # It should check first if someone already has it, and state who, vs swapping the borrower