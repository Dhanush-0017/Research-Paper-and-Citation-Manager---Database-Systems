"""CRUD routes for Author entity."""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, Author

authors_bp = Blueprint('authors', __name__, url_prefix='/authors')


@authors_bp.route('/')
def list_authors():
    authors = Author.query.order_by(Author.last_name, Author.first_name).all()
    return render_template('authors/list.html', authors=authors)


@authors_bp.route('/create', methods=['GET', 'POST'])
def create_author():
    if request.method == 'POST':
        author = Author(
            first_name=request.form['first_name'],
            last_name=request.form['last_name'],
            email=request.form.get('email', ''),
            affiliation=request.form.get('affiliation', '')
        )
        db.session.add(author)
        db.session.commit()
        flash('Author created successfully!', 'success')
        return redirect(url_for('authors.list_authors'))
    return render_template('authors/create.html')


@authors_bp.route('/<int:author_id>')
def view_author(author_id):
    author = Author.query.get_or_404(author_id)
    return render_template('authors/view.html', author=author)


@authors_bp.route('/<int:author_id>/edit', methods=['GET', 'POST'])
def edit_author(author_id):
    author = Author.query.get_or_404(author_id)
    if request.method == 'POST':
        author.first_name = request.form['first_name']
        author.last_name = request.form['last_name']
        author.email = request.form.get('email', '')
        author.affiliation = request.form.get('affiliation', '')
        db.session.commit()
        flash('Author updated successfully!', 'success')
        return redirect(url_for('authors.view_author', author_id=author.author_id))
    return render_template('authors/edit.html', author=author)


@authors_bp.route('/<int:author_id>/delete', methods=['POST'])
def delete_author(author_id):
    author = Author.query.get_or_404(author_id)
    db.session.delete(author)
    db.session.commit()
    flash('Author deleted successfully!', 'success')
    return redirect(url_for('authors.list_authors'))
