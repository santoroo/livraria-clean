import os
from flask import Flask
from infrastructure.container import Container

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def create_app() -> Flask:
    app = Flask(
        __name__,
        template_folder=os.path.join(_BASE, 'templates'),
        static_folder=os.path.join(_BASE, 'static'),
    )
    app.secret_key = 'livraria-clean-secret'

    container = Container()

    from adapters.controllers.bookstore_controller import create_bookstore_blueprint
    from adapters.controllers.book_controller import create_book_blueprint
    from adapters.controllers.reservation_controller import create_reservation_blueprint
    from adapters.controllers.alert_controller import create_alert_blueprint

    app.register_blueprint(create_bookstore_blueprint(container.book_uc))
    app.register_blueprint(create_book_blueprint(container.book_uc))
    app.register_blueprint(create_reservation_blueprint(container.reservation_uc, container.book_uc))
    app.register_blueprint(create_alert_blueprint(container.alert_uc, container.book_uc))

    return app
