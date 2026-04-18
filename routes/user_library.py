"""Routes for User Library (saving papers with notes)."""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, User, Paper, UserLibrary

user_library_bp = Blueprint('user_library', __name__, url_prefix='/library')


@user_library_bp.route('/')
def list_libraries():
    users = User.query.order_by(User.username).all()
    return render_template('user_library/list.html', users=users)


@user_library_bp.route('/user/<int:user_id>')
def view_library(user_id):
    user = User.query.get_or_404(user_id)
    entries = UserLibrary.query.filter_by(user_id=user_id).order_by(UserLibrary.saved_at.desc()).all()
    saved_paper_ids = [e.paper_id for e in entries]
    available_papers = Paper.query.filter(~Paper.paper_id.in_(saved_paper_ids)).order_by(Paper.title).all() if saved_paper_ids else Paper.query.order_by(Paper.title).all()
    return render_template('user_library/view.html', user=user, entries=entries, available_papers=available_papers)


@user_library_bp.route('/user/<int:user_id>/add', methods=['POST'])
def add_to_library(user_id):
    paper_id = int(request.form['paper_id'])
    notes = request.form.get('notes', '')
    existing = UserLibrary.query.filter_by(user_id=user_id, paper_id=paper_id).first()
    if existing:
        flash('Paper already in library.', 'warning')
    else:
        entry = UserLibrary(user_id=user_id, paper_id=paper_id, notes=notes)
        db.session.add(entry)
        db.session.commit()
        flash('Paper added to library!', 'success')
    return redirect(url_for('user_library.view_library', user_id=user_id))


@user_library_bp.route('/user/<int:user_id>/remove/<int:paper_id>', methods=['POST'])
def remove_from_library(user_id, paper_id):
    entry = UserLibrary.query.filter_by(user_id=user_id, paper_id=paper_id).first_or_404()
    db.session.delete(entry)
    db.session.commit()
    flash('Paper removed from library.', 'success')
    return redirect(url_for('user_library.view_library', user_id=user_id))


@user_library_bp.route('/user/<int:user_id>/edit-notes/<int:paper_id>', methods=['POST'])
def edit_notes(user_id, paper_id):
    entry = UserLibrary.query.filter_by(user_id=user_id, paper_id=paper_id).first_or_404()
    entry.notes = request.form.get('notes', '')
    db.session.commit()
    flash('Notes updated.', 'success')
    return redirect(url_for('user_library.view_library', user_id=user_id))
