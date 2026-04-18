"""CRUD routes for ReadingList entity."""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, ReadingList, User, Paper, list_paper

reading_lists_bp = Blueprint('reading_lists', __name__, url_prefix='/reading-lists')


@reading_lists_bp.route('/')
def list_reading_lists():
    lists = ReadingList.query.order_by(ReadingList.created_at.desc()).all()
    return render_template('reading_lists/list.html', lists=lists)


@reading_lists_bp.route('/create', methods=['GET', 'POST'])
def create_reading_list():
    if request.method == 'POST':
        rl = ReadingList(
            name=request.form['name'],
            description=request.form.get('description', ''),
            is_public=bool(request.form.get('is_public')),
            owner_id=int(request.form['owner_id'])
        )
        db.session.add(rl)
        db.session.commit()
        flash('Reading list created successfully!', 'success')
        return redirect(url_for('reading_lists.list_reading_lists'))
    users = User.query.order_by(User.username).all()
    return render_template('reading_lists/create.html', users=users)


@reading_lists_bp.route('/<int:list_id>')
def view_reading_list(list_id):
    rl = ReadingList.query.get_or_404(list_id)
    available_papers = Paper.query.filter(
        ~Paper.paper_id.in_([p.paper_id for p in rl.papers])
    ).order_by(Paper.title).all()
    return render_template('reading_lists/view.html', reading_list=rl, available_papers=available_papers)


@reading_lists_bp.route('/<int:list_id>/edit', methods=['GET', 'POST'])
def edit_reading_list(list_id):
    rl = ReadingList.query.get_or_404(list_id)
    if request.method == 'POST':
        rl.name = request.form['name']
        rl.description = request.form.get('description', '')
        rl.is_public = bool(request.form.get('is_public'))
        rl.owner_id = int(request.form['owner_id'])
        db.session.commit()
        flash('Reading list updated successfully!', 'success')
        return redirect(url_for('reading_lists.view_reading_list', list_id=rl.list_id))
    users = User.query.order_by(User.username).all()
    return render_template('reading_lists/edit.html', reading_list=rl, users=users)


@reading_lists_bp.route('/<int:list_id>/delete', methods=['POST'])
def delete_reading_list(list_id):
    rl = ReadingList.query.get_or_404(list_id)
    db.session.delete(rl)
    db.session.commit()
    flash('Reading list deleted successfully!', 'success')
    return redirect(url_for('reading_lists.list_reading_lists'))


@reading_lists_bp.route('/<int:list_id>/add-paper', methods=['POST'])
def add_paper_to_list(list_id):
    rl = ReadingList.query.get_or_404(list_id)
    paper_id = int(request.form['paper_id'])
    paper = Paper.query.get_or_404(paper_id)
    if paper not in rl.papers:
        rl.papers.append(paper)
        db.session.commit()
        flash(f'Paper added to {rl.name}!', 'success')
    else:
        flash('Paper is already in this list.', 'warning')
    return redirect(url_for('reading_lists.view_reading_list', list_id=list_id))


@reading_lists_bp.route('/<int:list_id>/remove-paper/<int:paper_id>', methods=['POST'])
def remove_paper_from_list(list_id, paper_id):
    rl = ReadingList.query.get_or_404(list_id)
    paper = Paper.query.get_or_404(paper_id)
    if paper in rl.papers:
        rl.papers.remove(paper)
        db.session.commit()
        flash('Paper removed from list.', 'success')
    return redirect(url_for('reading_lists.view_reading_list', list_id=list_id))
