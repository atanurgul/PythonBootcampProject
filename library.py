from typing import List, Optional
from book import Book

class Library:
    def __init__(self):
        self.books: List[Book] = []

    def add_book(self, book: Book) -> None:
        self.books.append(book)

    def get_books(self) -> List[Book]:
        return self.books

    def find_book(self, book_id: int) -> Optional[Book]:
        for book in self.books:
            if book.id == book_id:
                return book
        return None

    def remove_book(self, book_id: int) -> bool:
        book = self.find_book(book_id)
        if book:
            self.books.remove(book)
            return True
        return False
