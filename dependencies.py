from repositories.books import BookRepo

BOOKS = [
    {"id": 1, "title": "To Kill a Mockingbird", "author": "Harper Lee", "available": True},
    {"id": 2, "title": "1984", "author": "George Orwell", "available": True},
    {"id": 3, "title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "available": True},
    {"id": 4, "title": "One Hundred Years of Solitude", "author": "Gabriel García Márquez", "available": True},
    {"id": 5, "title": "Pride and Prejudice", "author": "Jane Austen", "available": True},
    {"id": 6, "title": "The Catcher in the Rye", "author": "J.D. Salinger", "available": True}
]


books_repo = BookRepo(BOOKS)