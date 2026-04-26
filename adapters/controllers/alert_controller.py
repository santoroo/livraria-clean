from flask import Blueprint, render_template, request, redirect, url_for, abort
from core.use_cases.alert_use_cases import AlertUseCases
from core.use_cases.book_use_cases import BookUseCases


def create_alert_blueprint(alert_uc: AlertUseCases, book_uc: BookUseCases) -> Blueprint:
    bp = Blueprint('alerts', __name__, url_prefix='/alerts')

    @bp.route('/new/<book_id>')
    def new(book_id):
        book = book_uc.get_by_id(book_id)
        if not book:
            abort(404)
        if book.available_copies > 0:
            return redirect(url_for('books.detail', book_id=book_id))
        return render_template('alerts/new.html', book=book)

    @bp.route('/', methods=['POST'])
    def create():
        book_id = request.form.get('book_id', '').strip()
        email = request.form.get('email', '').strip()
        if not book_id or not email:
            abort(400)
        try:
            alert = alert_uc.register(book_id, email)
        except ValueError:
            abort(409)
        return render_template('alerts/confirmation.html', alert=alert)

    return bp
