class BookRepo:
    def __init__(self, initial: list[dict] | None = None):
        self._books = []
        self.next_id = 1
        if initial:
            for book in initial:
                self.save(book)

    def save(self, book: dict):
        new_book = book
        new_book["id"] = self.next_id
        new_book.setdefault("available", True)
        self._books.append(new_book)
        self.next_id += 1
        return new_book

    def get_all(self, q: str | None = None, available_only: bool = False) -> list[dict]:
        result = self._books
        if q:
            q_lower = q.lower()
            result = [book
                      for book in result
                      if q_lower in book["title"].lower() | q_lower in book["author"].lower()
                      ]
        if available_only:
            result = [book for book in result if book["available"]]
        return result



    def get_book(self, book_id: int):
        for book in self._books:
            if book["id"] == book_id:
                return book
        return None

    def update(self, book_id: int, **fields):
        book = self.get_book(book_id)
        if book is None:
            return None
        book.update(fields)
        return book

    def delete(self, book_id: int):
        for i, book in enumerate(self._books):
            if book["id"] == book_id:
                self._books.pop(i)
                return True
        return False


