from fastapi import FastAPI, HTTPException
from typing import List
from book import Book
from library import Library

app = FastAPI()
library = Library()

@app.post("/books", response_model=Book)
def create_book(book: Book):
    library.add_book(book)
    return book

@app.get("/books", response_model=List[Book])
def read_books():
    return library.get_books()

@app.get("/books/{book_id}", response_model=Book)
def read_book(book_id: int):
    book = library.find_book(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    success = library.remove_book(book_id)
    if not success:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"detail": "Book deleted"}
