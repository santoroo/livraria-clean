from abc import ABC, abstractmethod
from core.entities.alert import AvailabilityAlert


class AlertRepository(ABC):

    @abstractmethod
    def save(self, alert: AvailabilityAlert) -> None: ...

    @abstractmethod
    def get_by_book(self, book_id: str) -> list[AvailabilityAlert]: ...
