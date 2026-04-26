from flask import Blueprint, render_template, request, abort
from core.use_cases.book_use_cases import BookUseCases

_CATEGORIES = ['ficção', 'técnico', 'infantil']


def create_book_blueprint(book_uc: BookUseCases) -> Blueprint:
    bp = Blueprint('books', __name__, url_prefix='/books')

    @bp.route('/')
    def list_books():
        category = request.args.get('category', '')
        books = book_uc.search(category, 'category') if category else book_uc.get_all()
        return render_template('books/list.html', books=books,
                               categories=_CATEGORIES, selected_category=category)

    @bp.route('/search')
    def search():
        query = request.args.get('q', '').strip()
        filter_by = request.args.get('by', 'all')
        books = book_uc.search(query, filter_by) if query else book_uc.get_all()
        return render_template('books/list.html', books=books, categories=_CATEGORIES,
                               query=query, filter_by=filter_by, selected_category='')

    @bp.route('/<book_id>')
    def detail(book_id):
        book = book_uc.get_by_id(book_id)
        if not book:
            abort(404)
        suggestions = book_uc.get_suggestions(book_id, book.category)
        return render_template('books/detail.html', book=book, suggestions=suggestions)

    return bp
