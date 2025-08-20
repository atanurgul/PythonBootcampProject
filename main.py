from library import Library

def menu():
    print("\n--- Library Management ---")
    print("1. Add Book Manually")
    print("2. Add Book by ISBN (API)")
    print("3. Remove Book")
    print("4. List Books")
    print("5. Exit")

def main():
    library = Library()
    while True:
        menu()
        choice = input("Choose: ")
        if choice == "1":
            title = input("Title: ")
            author = input("Author: ")
            year = input("Year: ")
            isbn = input("ISBN: ")
            library.add_book(title, author, year, isbn)
            print("Book added!")
        elif choice == "2":
            isbn = input("Enter ISBN: ")
            info = library.fetch_book_info(isbn)
            if info:
                title, author, year, isbn = info
                library.add_book(title, author, year, isbn)
                print("Book added from API!")
            else:
                print("Book not found in API.")
        elif choice == "3":
            isbn = input("ISBN to remove: ")
            library.remove_book(isbn)
            print("Book removed!")
        elif choice == "4":
            books = library.list_books()
            if books:
                for book in books:
                    print(book)
            else:
                print("No books in library.")
        elif choice == "5":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
