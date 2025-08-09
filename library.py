class Library:
    def __init__(self):
        self.books = {}

    def has_book(self, book_name):
        return book_name in self.books

    def get_books(self):
        return self.books

class LibraryManager(Library):
    def add_book(self, book_name):
        if self.has_book(book_name):
            print(f"Book '{book_name}' already exists.")
        else:
            self.books[book_name] = True
            print(f"Book '{book_name}' added.")

    def update_book(self, old_name, new_name):
        if not self.has_book(old_name):
            print(f"Error: Book '{old_name}' not found.")
            return
        if self.has_book(new_name):
            print(f"Error: Book '{new_name}' already exists.")
            return
        self.books[new_name] = self.books.pop(old_name)
        print(f"Book '{old_name}' updated to '{new_name}'.")

    def borrow_book(self, book_name):
        if not self.has_book(book_name):
            print(f"Error: Book '{book_name}' not found.")
            return
        if not self.books[book_name]:
            print(f"Book '{book_name}' is already borrowed.")
            return
        self.books[book_name] = False
        print(f"You have borrowed '{book_name}'.")

    def return_book(self, book_name):
        if not self.has_book(book_name):
            print(f"Error: Book '{book_name}' not found.")
            return
        if self.books[book_name]:
            print(f"Book '{book_name}' was not borrowed.")
            return
        self.books[book_name] = True
        print(f"You have returned '{book_name}'.")

def main():
    lib = LibraryManager()
    lib.books = {
        "Python 101": True,
        "Data Science": True,
        "Machine Learning": True,
        "Algorithms": True
    }
    while True:
        print("\n--- Library Menu ---")
        print("1. Add Book")
        print("2. Update Book Name")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Show Books")
        print("6. Exit")
        choice = input("Select an option: ")
        if choice == "1":
            book = input("Enter book name to add: ")
            lib.add_book(book)
        elif choice == "2":
            old = input("Enter current book name: ")
            new = input("Enter new book name: ")
            lib.update_book(old, new)
        elif choice == "3":
            book = input("Enter book name to borrow: ")
            lib.borrow_book(book)
        elif choice == "4":
            book = input("Enter book name to return: ")
            lib.return_book(book)
        elif choice == "5":
            print("Books in library:")
            for name, available in lib.get_books().items():
                status = "Available" if available else "Borrowed"
                print(f" - {name} [{status}]")
        elif choice == "6":
            print("Exiting Library Management. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()
