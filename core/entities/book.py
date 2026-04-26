from dataclasses import dataclass


@dataclass
class Book:
    id: str
    title: str
    author: str
    category: str
    price: float
    available_copies: int
    description: str = ''

    @staticmethod
    def from_dict(d: dict) -> 'Book':
        return Book(
            id=d['id'],
            title=d['title'],
            author=d['author'],
            category=d['category'],
            price=float(d['price']),
            available_copies=int(d['available_copies']),
            description=d.get('description', ''),
        )

    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'title': self.title,
            'author': self.author,
            'category': self.category,
            'price': self.price,
            'available_copies': self.available_copies,
            'description': self.description,
        }
