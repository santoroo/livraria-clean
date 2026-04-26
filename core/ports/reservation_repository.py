from abc import ABC, abstractmethod
from core.entities.reservation import Reservation


class ReservationRepository(ABC):

    @abstractmethod
    def get_by_id(self, res_id: str) -> Reservation | None: ...

    @abstractmethod
    def save(self, reservation: Reservation) -> None: ...
