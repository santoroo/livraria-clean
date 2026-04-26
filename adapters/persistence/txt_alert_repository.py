import csv
import os
from core.ports.alert_repository import AlertRepository
from core.entities.alert import AvailabilityAlert

_DATA = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'alerts.txt')
_FIELDS = ['id', 'book_id', 'book_title', 'email', 'registered_at']


class TxtAlertRepository(AlertRepository):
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

    def save(self, alert: AvailabilityAlert) -> None:
        rows = self._load()
        rows.append(alert.to_dict())
        self._save(rows)

    def get_by_book(self, book_id: str) -> list[AvailabilityAlert]:
        return [AvailabilityAlert.from_dict(r) for r in self._load() if r['book_id'] == book_id]
