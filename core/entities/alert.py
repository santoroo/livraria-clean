from dataclasses import dataclass


@dataclass
class AvailabilityAlert:
    """Registra interesse de um usuário em um livro esgotado."""
    id: str
    book_id: str
    book_title: str
    email: str
    registered_at: str

    @staticmethod
    def from_dict(d: dict) -> 'AvailabilityAlert':
        return AvailabilityAlert(
            id=d['id'],
            book_id=d['book_id'],
            book_title=d['book_title'],
            email=d['email'],
            registered_at=d['registered_at'],
        )

    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'book_id': self.book_id,
            'book_title': self.book_title,
            'email': self.email,
            'registered_at': self.registered_at,
        }
