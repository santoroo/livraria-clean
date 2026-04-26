import uuid
from datetime import datetime
from core.ports.alert_repository import AlertRepository
from core.entities.alert import AvailabilityAlert
from core.use_cases.book_use_cases import BookUseCases


class AlertUseCases:
    def __init__(self, repo: AlertRepository, book_uc: BookUseCases) -> None:
        self._repo = repo
        self._book_uc = book_uc

    def register(self, book_id: str, email: str) -> AvailabilityAlert:
        book = self._book_uc.get_by_id(book_id)
        if not book:
            raise ValueError('Livro não encontrado')
        if book.available_copies > 0:
            raise ValueError('Livro disponível — faça uma reserva diretamente')
        alert = AvailabilityAlert(
            id=uuid.uuid4().hex[:8],
            book_id=book_id,
            book_title=book.title,
            email=email,
            registered_at=datetime.now().strftime('%d/%m/%Y %H:%M'),
        )
        self._repo.save(alert)
        return alert

    def get_by_book(self, book_id: str) -> list[AvailabilityAlert]:
        return self._repo.get_by_book(book_id)
