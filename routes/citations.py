"""Routes for managing citation relationships between papers."""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, Paper, citation

citations_bp = Blueprint('citations', __name__, url_prefix='/citations')


@citations_bp.route('/')
def list_citations():
    from sqlalchemy import text
    rows = db.session.execute(text("""
        SELECT c.citing_paper_id, p1.title AS citing_title,
               c.cited_paper_id,  p2.title AS cited_title
        FROM citation c
        JOIN paper p1 ON c.citing_paper_id = p1.paper_id
        JOIN paper p2 ON c.cited_paper_id  = p2.paper_id
        ORDER BY p1.title, p2.title
    """)).fetchall()
    return render_template('citations/list.html', citations=rows)


@citations_bp.route('/create', methods=['GET', 'POST'])
def create_citation():
    if request.method == 'POST':
        citing_id = int(request.form['citing_paper_id'])
        cited_id = int(request.form['cited_paper_id'])
        if citing_id == cited_id:
            flash('A paper cannot cite itself.', 'danger')
        else:
            existing = db.session.execute(
                citation.select().where(
                    (citation.c.citing_paper_id == citing_id) &
                    (citation.c.cited_paper_id == cited_id)
                )
            ).fetchone()
            if existing:
                flash('This citation link already exists.', 'warning')
            else:
                db.session.execute(citation.insert().values(
                    citing_paper_id=citing_id, cited_paper_id=cited_id
                ))
                db.session.commit()
                flash('Citation link created!', 'success')
                return redirect(url_for('citations.list_citations'))

    papers = Paper.query.order_by(Paper.title).all()
    return render_template('citations/create.html', papers=papers)


@citations_bp.route('/delete', methods=['POST'])
def delete_citation():
    citing_id = int(request.form['citing_paper_id'])
    cited_id = int(request.form['cited_paper_id'])
    db.session.execute(
        citation.delete().where(
            (citation.c.citing_paper_id == citing_id) &
            (citation.c.cited_paper_id == cited_id)
        )
    )
    db.session.commit()
    flash('Citation link removed.', 'success')
    return redirect(url_for('citations.list_citations'))
