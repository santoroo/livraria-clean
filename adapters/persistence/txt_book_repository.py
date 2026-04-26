import csv
import os
from core.ports.book_repository import BookRepository
from core.entities.book import Book

_DATA = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'books.txt')
_FIELDS = ['id', 'title', 'author', 'category', 'price', 'available_copies', 'description']


class TxtBookRepository(BookRepository):
    def _load(self) -> list[dict]:
        if not os.path.exists(_DATA):
            return []
        with open(_DATA, encoding='utf-8', newline='') as f:
            return list(csv.DictReader(f, delimiter='|'))

    def _save(self, rows: list[dict]) -> None:
        with open(_DATA, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=_FIELDS, delimiter='|')
            writer.writeheader()
            writer.writerows(rows)

    def get_all(self) -> list[Book]:
        return [Book.from_dict(r) for r in self._load()]

    def get_by_id(self, book_id: str) -> Book | None:
        for r in self._load():
            if r['id'] == book_id:
                return Book.from_dict(r)
        return None

    def save(self, book: Book) -> None:
        rows = self._load()
        for i, r in enumerate(rows):
            if r['id'] == book.id:
                rows[i] = book.to_dict()
                self._save(rows)
                return
        rows.append(book.to_dict())
        self._save(rows)
