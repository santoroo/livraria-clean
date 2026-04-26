import csv
import os
from core.ports.reservation_repository import ReservationRepository
from core.entities.reservation import Reservation

_DATA = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'reservations.txt')
_FIELDS = ['id', 'book_id', 'book_title', 'customer_name', 'customer_email', 'reserved_at', 'status']


class TxtReservationRepository(ReservationRepository):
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

    def get_by_id(self, res_id: str) -> Reservation | None:
        for r in self._load():
            if r['id'] == res_id:
                return Reservation.from_dict(r)
        return None

    def save(self, reservation: Reservation) -> None:
        rows = self._load()
        for i, r in enumerate(rows):
            if r['id'] == reservation.id:
                rows[i] = reservation.to_dict()
                self._save(rows)
                return
        rows.append(reservation.to_dict())
        self._save(rows)
