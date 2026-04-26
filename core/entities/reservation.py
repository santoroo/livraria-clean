from dataclasses import dataclass


@dataclass
class Reservation:
    id: str
    book_id: str
    book_title: str
    customer_name: str
    customer_email: str
    reserved_at: str
    status: str  # 'ativa' | 'cancelada'

    @staticmethod
    def from_dict(d: dict) -> 'Reservation':
        return Reservation(
            id=d['id'],
            book_id=d['book_id'],
            book_title=d['book_title'],
            customer_name=d['customer_name'],
            customer_email=d['customer_email'],
            reserved_at=d['reserved_at'],
            status=d['status'],
        )

    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'book_id': self.book_id,
            'book_title': self.book_title,
            'customer_name': self.customer_name,
            'customer_email': self.customer_email,
            'reserved_at': self.reserved_at,
            'status': self.status,
        }
