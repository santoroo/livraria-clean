# Livraria Clean — Exercício 4 (Lab 7)

Aplicação web de livraria implementada com **Arquitetura Clean** usando Python e Flask.

**Disciplina:** Engenharia de Software — Mackenzie  
**Exercício:** Lab 7 — Exercício 4 (Arquitetura Clean + DIP + TXT)

---

## Nova Feature: Aviso de Disponibilidade 🔔

Quando um livro está esgotado, o usuário pode cadastrar seu e-mail para ser avisado assim que voltar ao estoque. Os avisos são salvos em `data/alerts.txt`.

---

## Arquitetura Clean

```
┌──────────────────────────────────────────────────────────────┐
│  CORE  (núcleo — zero dependências externas)                 │
│                                                              │
│  core/entities/   → Book, Reservation, AvailabilityAlert,   │
│                     Bookstore  (objetos de domínio puros)    │
│                                                              │
│  core/ports/      → BookRepository, ReservationRepository,  │
│                     AlertRepository  (interfaces abstratas)  │
│                     ← aqui está o DIP: o core define o       │
│                       contrato; quem implementa fica fora    │
│                                                              │
│  core/use_cases/  → BookUseCases, ReservationUseCases,       │
│                     AlertUseCases  (regras de aplicação)     │
├──────────────────────────────────────────────────────────────┤
│  ADAPTERS  (implementações concretas)                        │
│                                                              │
│  adapters/persistence/  → TxtBookRepository,                │
│    TxtReservationRepository, TxtAlertRepository             │
│    (implementam as interfaces do core — leem/escrevem TXT)  │
│                                                              │
│  adapters/controllers/  → blueprints Flask (só HTTP)        │
│    recebem request, chamam use cases, devolvem response      │
├──────────────────────────────────────────────────────────────┤
│  INFRASTRUCTURE  (cola tudo junto)                           │
│                                                              │
│  infrastructure/container.py  → instancia repositórios TXT  │
│    e injeta nos use cases (Dependency Injection)             │
│                                                              │
│  infrastructure/flask_app.py  → cria o app Flask e registra │
│    os blueprints já com as dependências injetadas            │
└──────────────────────────────────────────────────────────────┘
```

**Regra de dependência:** as setas sempre apontam para dentro.  
`Infrastructure → Adapters → Core`  
O core **nunca** importa nada de fora dele mesmo.

---

## DIP em prática

```python
# core/ports/book_repository.py  (interface — dentro do core)
class BookRepository(ABC):
    @abstractmethod
    def get_all(self) -> list[Book]: ...

# adapters/persistence/txt_book_repository.py  (implementação concreta)
class TxtBookRepository(BookRepository):   # depende do core, não o contrário
    def get_all(self) -> list[Book]:
        # lê de books.txt

# infrastructure/container.py  (injeção de dependência)
book_repo = TxtBookRepository()          # poderia ser JsonRepo, SqlRepo...
book_uc   = BookUseCases(book_repo)      # use case não sabe qual implementação
```

Para trocar de TXT para banco de dados, basta criar `SqlBookRepository(BookRepository)` — o core não muda.

---

## Persistência em TXT

Dados salvos com `|` como delimitador:

```
# data/books.txt
id|title|author|category|price|available_copies|description
1|O Senhor dos Anéis|J.R.R. Tolkien|ficção|89.90|3|A épica jornada...

# data/reservations.txt
id|book_id|book_title|customer_name|customer_email|reserved_at|status

# data/alerts.txt
id|book_id|book_title|email|registered_at
```

---

## Como rodar

```bash
git clone https://github.com/santoroo/livraria-clean.git
cd livraria-clean
pip install flask
python run.py
```

Abra **http://127.0.0.1:5000**

---

## Rotas

| Método | Rota | Descrição |
|---|---|---|
| GET | `/` | Página inicial com destaques |
| GET | `/info` | Informações da livraria |
| GET | `/books/` | Listagem com filtro por categoria |
| GET | `/books/search?q=&by=` | Busca por título, autor ou categoria |
| GET | `/books/<id>` | Detalhe do livro + sugestões |
| GET | `/reservations/new/<id>` | Formulário de reserva |
| POST | `/reservations/` | Confirma reserva |
| GET | `/reservations/<id>` | Visualiza reserva |
| POST | `/reservations/<id>/cancel` | Cancela reserva |
| GET | `/alerts/new/<id>` | Formulário de aviso de disponibilidade |
| POST | `/alerts/` | Cadastra aviso |

---

## Tecnologias

- **Python 3** + **Flask**
- **Jinja2** — templates
- **CSS puro** — estilização
- **TXT (pipe-delimited)** — persistência de dados
