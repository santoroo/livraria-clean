from adapters.persistence.txt_book_repository import TxtBookRepository
from adapters.persistence.txt_reservation_repository import TxtReservationRepository
from adapters.persistence.txt_alert_repository import TxtAlertRepository
from core.use_cases.book_use_cases import BookUseCases
from core.use_cases.reservation_use_cases import ReservationUseCases
from core.use_cases.alert_use_cases import AlertUseCases


class Container:
    """Monta e injeta todas as dependências (DIP)."""

    def __init__(self) -> None:
        book_repo = TxtBookRepository()
        reservation_repo = TxtReservationRepository()
        alert_repo = TxtAlertRepository()

        self.book_uc = BookUseCases(book_repo)
        self.reservation_uc = ReservationUseCases(reservation_repo, self.book_uc)
        self.alert_uc = AlertUseCases(alert_repo, self.book_uc)
