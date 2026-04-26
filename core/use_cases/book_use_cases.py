from core.ports.book_repository import BookRepository
from core.entities.book import Book


class BookUseCases:
    def __init__(self, repo: BookRepository) -> None:
        self._repo = repo

    def get_all(self) -> list[Book]:
        return self._repo.get_all()

    def get_by_id(self, book_id: str) -> Book | None:
        return self._repo.get_by_id(book_id)

    def search(self, query: str, filter_by: str = 'all') -> list[Book]:
        q = query.lower()
        books = self._repo.get_all()
        if filter_by == 'title':
            return [b for b in books if q in b.title.lower()]
        if filter_by == 'author':
            return [b for b in books if q in b.author.lower()]
        if filter_by == 'category':
            return [b for b in books if q in b.category.lower()]
        return [b for b in books if q in b.title.lower() or q in b.author.lower() or q in b.category.lower()]

    def get_suggestions(self, book_id: str, category: str, limit: int = 3) -> list[Book]:
        return [b for b in self._repo.get_all() if b.category == category and b.id != book_id][:limit]

    def get_featured(self, limit: int = 4) -> list[Book]:
        books = self._repo.get_all()
        available = [b for b in books if b.available_copies > 0]
        return available[:limit]

    def decrement_copies(self, book_id: str) -> None:
        book = self._repo.get_by_id(book_id)
        if not book or book.available_copies <= 0:
            raise ValueError('Sem exemplares disponíveis')
        book.available_copies -= 1
        self._repo.save(book)

    def increment_copies(self, book_id: str) -> None:
        book = self._repo.get_by_id(book_id)
        if not book:
            raise ValueError('Livro não encontrado')
        book.available_copies += 1
        self._repo.save(book)
