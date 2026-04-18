"""Reporting query routes – aggregation and analysis."""

from flask import Blueprint, render_template
from models import db
from sqlalchemy import text

reports_bp = Blueprint('reports', __name__, url_prefix='/reports')


@reports_bp.route('/')
def reports_index():
    return render_template('reports/index.html')


@reports_bp.route('/papers-by-venue')
def papers_by_venue():
    """Report 1: Number of papers published in each venue."""
    rows = db.session.execute(text("""
        SELECT v.venue_id, v.name, v.type, COUNT(p.paper_id) AS paper_count
        FROM venue v
        LEFT JOIN paper p ON v.venue_id = p.venue_id
        GROUP BY v.venue_id, v.name, v.type
        ORDER BY paper_count DESC
    """)).fetchall()
    return render_template('reports/papers_by_venue.html', rows=rows)


@reports_bp.route('/most-cited')
def most_cited_papers():
    """Report 2: Top 10 most-cited papers."""
    rows = db.session.execute(text("""
        SELECT p.paper_id, p.title, p.pub_year, p.citation_count,
               v.name AS venue_name
        FROM paper p
        LEFT JOIN venue v ON p.venue_id = v.venue_id
        ORDER BY p.citation_count DESC
        LIMIT 10
    """)).fetchall()
    return render_template('reports/most_cited.html', rows=rows)


@reports_bp.route('/papers-by-author')
def papers_by_author():
    """Report 3: Number of papers per author."""
    rows = db.session.execute(text("""
        SELECT a.author_id, a.first_name, a.last_name, a.affiliation,
               COUNT(pa.paper_id) AS paper_count
        FROM author a
        LEFT JOIN paper_author pa ON a.author_id = pa.author_id
        GROUP BY a.author_id, a.first_name, a.last_name, a.affiliation
        ORDER BY paper_count DESC
    """)).fetchall()
    return render_template('reports/papers_by_author.html', rows=rows)


@reports_bp.route('/papers-by-year')
def papers_by_year():
    """Report 4: Paper count per publication year."""
    rows = db.session.execute(text("""
        SELECT pub_year, COUNT(*) AS paper_count
        FROM paper
        GROUP BY pub_year
        ORDER BY pub_year DESC
    """)).fetchall()
    return render_template('reports/papers_by_year.html', rows=rows)
