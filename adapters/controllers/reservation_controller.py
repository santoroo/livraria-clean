from flask import Blueprint, render_template, request, redirect, url_for, abort
from core.use_cases.reservation_use_cases import ReservationUseCases
from core.use_cases.book_use_cases import BookUseCases


def create_reservation_blueprint(reservation_uc: ReservationUseCases, book_uc: BookUseCases) -> Blueprint:
    bp = Blueprint('reservations', __name__, url_prefix='/reservations')

    @bp.route('/new/<book_id>')
    def new(book_id):
        book = book_uc.get_by_id(book_id)
        if not book or book.available_copies == 0:
            abort(404)
        return render_template('reservations/new.html', book=book)

    @bp.route('/', methods=['POST'])
    def create():
        book_id = request.form.get('book_id', '').strip()
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        if not book_id or not name or not email:
            abort(400)
        try:
            reservation = reservation_uc.create(book_id, name, email)
        except ValueError:
            abort(409)
        return redirect(url_for('reservations.confirmation', res_id=reservation.id))

    @bp.route('/<res_id>')
    def confirmation(res_id):
        reservation = reservation_uc.get_by_id(res_id)
        if not reservation:
            abort(404)
        return render_template('reservations/confirmation.html', reservation=reservation)

    @bp.route('/<res_id>/cancel', methods=['POST'])
    def cancel(res_id):
        try:
            reservation = reservation_uc.cancel(res_id)
        except ValueError:
            abort(404)
        return render_template('reservations/confirmation.html', reservation=reservation)

    return bp
