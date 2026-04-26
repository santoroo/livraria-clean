from abc import ABC, abstractmethod
from core.entities.book import Book


class BookRepository(ABC):
    """Porta de saída — o core define o contrato, o adapter implementa."""

    @abstractmethod
    def get_all(self) -> list[Book]: ...

    @abstractmethod
    def get_by_id(self, book_id: str) -> Book | None: ...

    @abstractmethod
    def save(self, book: Book) -> None: ...
