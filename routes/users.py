"""CRUD routes for User entity."""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, User

users_bp = Blueprint('users', __name__, url_prefix='/users')


@users_bp.route('/')
def list_users():
    users = User.query.order_by(User.user_id).all()
    return render_template('users/list.html', users=users)


@users_bp.route('/create', methods=['GET', 'POST'])
def create_user():
    if request.method == 'POST':
        user = User(
            username=request.form['username'],
            email=request.form['email'],
            password_hash=request.form.get('password', 'default_hash'),
            full_name=request.form['full_name'],
            affiliation=request.form.get('affiliation', '')
        )
        db.session.add(user)
        db.session.commit()
        flash('User created successfully!', 'success')
        return redirect(url_for('users.list_users'))
    return render_template('users/create.html')


@users_bp.route('/<int:user_id>')
def view_user(user_id):
    user = User.query.get_or_404(user_id)
    return render_template('users/view.html', user=user)


@users_bp.route('/<int:user_id>/edit', methods=['GET', 'POST'])
def edit_user(user_id):
    user = User.query.get_or_404(user_id)
    if request.method == 'POST':
        user.username = request.form['username']
        user.email = request.form['email']
        user.full_name = request.form['full_name']
        user.affiliation = request.form.get('affiliation', '')
        db.session.commit()
        flash('User updated successfully!', 'success')
        return redirect(url_for('users.view_user', user_id=user.user_id))
    return render_template('users/edit.html', user=user)


@users_bp.route('/<int:user_id>/delete', methods=['POST'])
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    flash('User deleted successfully!', 'success')
    return redirect(url_for('users.list_users'))
