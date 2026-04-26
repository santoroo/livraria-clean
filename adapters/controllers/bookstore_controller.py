from flask import Blueprint, render_template
from core.use_cases.book_use_cases import BookUseCases
from core.entities.bookstore import Bookstore


def create_bookstore_blueprint(book_uc: BookUseCases) -> Blueprint:
    bp = Blueprint('bookstore', __name__)

    @bp.route('/')
    def index():
        featured = book_uc.get_featured(4)
        return render_template('index.html', books=featured)

    @bp.route('/info')
    def info():
        return render_template('bookstore/info.html', bookstore=Bookstore)

    return bp
