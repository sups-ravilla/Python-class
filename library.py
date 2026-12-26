class Books:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def borrow(self):
        borrowed = str(input("Would you like to borrow a book? : "))
        if borrowed == 'Yes' or borrowed == 'yes':
            print("Good we have a wide range of books ranged from kindergarden to adult books")
        else:
            print("Then you must be here to return or browse")

    def return_book(self):
        retrun_library_book = str(input("Are you here to return a book? : "))
        if retrun_library_book == 'Yes' or retrun_library_book == 'yes':
            print("What books are you planning to return")
        else:
            print("I see that you here to browse instead.")

book1 = Books("The Fellowship of the Ring", "J.R.R Tolkien")
book2 = Books("The Hunger Games", "Suzanne Collins")
book3 = Books("The Chamber of Secrets", "J.K Rowling")


print(f"Book 1: {book1.title} by {book1.author}")
print(f"Book 2: {book2.title} by {book2.author}")
print(f"Book 3: {book3.title} by {book3.author}")


book1.borrow()
book1.return_book()
