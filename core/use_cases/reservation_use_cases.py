import uuid
from datetime import datetime
from core.ports.reservation_repository import ReservationRepository
from core.entities.reservation import Reservation
from core.use_cases.book_use_cases import BookUseCases


class ReservationUseCases:
    def __init__(self, repo: ReservationRepository, book_uc: BookUseCases) -> None:
        self._repo = repo
        self._book_uc = book_uc

    def create(self, book_id: str, customer_name: str, customer_email: str) -> Reservation:
        book = self._book_uc.get_by_id(book_id)
        if not book:
            raise ValueError('Livro não encontrado')
        if book.available_copies <= 0:
            raise ValueError('Sem exemplares disponíveis')
        self._book_uc.decrement_copies(book_id)
        reservation = Reservation(
            id=uuid.uuid4().hex[:8].upper(),
            book_id=book_id,
            book_title=book.title,
            customer_name=customer_name,
            customer_email=customer_email,
            reserved_at=datetime.now().strftime('%d/%m/%Y %H:%M'),
            status='ativa',
        )
        self._repo.save(reservation)
        return reservation

    def get_by_id(self, res_id: str) -> Reservation | None:
        return self._repo.get_by_id(res_id)

    def cancel(self, res_id: str) -> Reservation:
        reservation = self._repo.get_by_id(res_id)
        if not reservation:
            raise ValueError('Reserva não encontrada')
        if reservation.status == 'cancelada':
            raise ValueError('Reserva já cancelada')
        reservation.status = 'cancelada'
        self._repo.save(reservation)
        self._book_uc.increment_copies(reservation.book_id)
        return reservation
