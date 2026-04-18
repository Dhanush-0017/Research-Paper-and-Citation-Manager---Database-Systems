"""CRUD routes for Paper entity."""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, Paper, Venue, Author, paper_author
from sqlalchemy import text

papers_bp = Blueprint('papers', __name__, url_prefix='/papers')


@papers_bp.route('/')
def list_papers():
    search = request.args.get('search', '')
    year = request.args.get('year', '')
    venue_id = request.args.get('venue_id', '')

    query = Paper.query

    if search:
        query = query.filter(Paper.title.ilike(f'%{search}%'))
    if year:
        query = query.filter(Paper.pub_year == int(year))
    if venue_id:
        query = query.filter(Paper.venue_id == int(venue_id))

    papers = query.order_by(Paper.pub_year.desc(), Paper.title).all()
    venues = Venue.query.order_by(Venue.name).all()
    return render_template('papers/list.html', papers=papers, venues=venues,
                           search=search, year=year, venue_id=venue_id)


@papers_bp.route('/create', methods=['GET', 'POST'])
def create_paper():
    if request.method == 'POST':
        paper = Paper(
            title=request.form['title'],
            abstract=request.form.get('abstract', ''),
            pub_year=int(request.form['pub_year']),
            doi=request.form.get('doi', ''),
            citation_count=int(request.form.get('citation_count', 0)),
            venue_id=int(request.form['venue_id']) if request.form.get('venue_id') else None
        )
        db.session.add(paper)
        db.session.flush()  # Get paper_id

        # Link authors
        author_ids = request.form.getlist('author_ids')
        for i, aid in enumerate(author_ids):
            if aid:
                stmt = paper_author.insert().values(
                    paper_id=paper.paper_id, author_id=int(aid), author_order=i+1
                )
                db.session.execute(stmt)

        db.session.commit()
        flash('Paper created successfully!', 'success')
        return redirect(url_for('papers.list_papers'))

    venues = Venue.query.order_by(Venue.name).all()
    authors = Author.query.order_by(Author.last_name).all()
    return render_template('papers/create.html', venues=venues, authors=authors)


@papers_bp.route('/<int:paper_id>')
def view_paper(paper_id):
    paper = Paper.query.get_or_404(paper_id)
    # Get authors in order
    author_rows = db.session.execute(
        text("""
            SELECT a.author_id, a.first_name, a.last_name, pa.author_order
            FROM author a
            JOIN paper_author pa ON a.author_id = pa.author_id
            WHERE pa.paper_id = :pid
            ORDER BY pa.author_order
        """),
        {'pid': paper_id}
    ).fetchall()
    return render_template('papers/view.html', paper=paper, author_rows=author_rows)


@papers_bp.route('/<int:paper_id>/edit', methods=['GET', 'POST'])
def edit_paper(paper_id):
    paper = Paper.query.get_or_404(paper_id)
    if request.method == 'POST':
        paper.title = request.form['title']
        paper.abstract = request.form.get('abstract', '')
        paper.pub_year = int(request.form['pub_year'])
        paper.doi = request.form.get('doi', '')
        paper.citation_count = int(request.form.get('citation_count', 0))
        paper.venue_id = int(request.form['venue_id']) if request.form.get('venue_id') else None

        # Re-link authors
        db.session.execute(paper_author.delete().where(paper_author.c.paper_id == paper_id))
        author_ids = request.form.getlist('author_ids')
        for i, aid in enumerate(author_ids):
            if aid:
                stmt = paper_author.insert().values(
                    paper_id=paper.paper_id, author_id=int(aid), author_order=i+1
                )
                db.session.execute(stmt)

        db.session.commit()
        flash('Paper updated successfully!', 'success')
        return redirect(url_for('papers.view_paper', paper_id=paper.paper_id))

    venues = Venue.query.order_by(Venue.name).all()
    authors = Author.query.order_by(Author.last_name).all()
    current_author_ids = [a.author_id for a in paper.authors]
    return render_template('papers/edit.html', paper=paper, venues=venues,
                           authors=authors, current_author_ids=current_author_ids)


@papers_bp.route('/<int:paper_id>/delete', methods=['POST'])
def delete_paper(paper_id):
    paper = Paper.query.get_or_404(paper_id)
    db.session.delete(paper)
    db.session.commit()
    flash('Paper deleted successfully!', 'success')
    return redirect(url_for('papers.list_papers'))
