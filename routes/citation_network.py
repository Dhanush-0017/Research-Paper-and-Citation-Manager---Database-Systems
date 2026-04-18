from flask import Blueprint, render_template, request
from models import db, Paper
from sqlalchemy import text

citation_network_bp = Blueprint('citation_network', __name__)

@citation_network_bp.route('/citation-network', methods=['GET'])
def citation_network():
    papers = Paper.query.order_by(Paper.title).all()
    selected_paper = None
    results = []

    paper_id = request.args.get('paper_id', type=int)

    if paper_id:
        selected_paper = Paper.query.get(paper_id)

        sql = text("""
            WITH RECURSIVE citation_network AS (
                SELECT paper_id, title, pub_year, citation_count,
                       0 AS depth, ARRAY[paper_id] AS visited
                FROM paper WHERE paper_id = :pid

                UNION ALL

                SELECT p.paper_id, p.title, p.pub_year, p.citation_count,
                       cn.depth + 1, cn.visited || p.paper_id
                FROM citation_network cn
                JOIN citation c
                    ON c.citing_paper_id = cn.paper_id
                    OR c.cited_paper_id = cn.paper_id
                JOIN paper p
                    ON p.paper_id = CASE
                        WHEN c.citing_paper_id = cn.paper_id THEN c.cited_paper_id
                        ELSE c.citing_paper_id END
                WHERE cn.depth < 3
                  AND NOT (p.paper_id = ANY(cn.visited))
            )
            SELECT DISTINCT ON (paper_id)
                paper_id, title, pub_year, citation_count, depth
            FROM citation_network
            WHERE paper_id != :pid
            ORDER BY paper_id, depth
        """)

        rows = db.session.execute(sql, {'pid': paper_id}).fetchall()
        results = sorted(rows, key=lambda r: (r.depth, -r.citation_count))

    return render_template('citation_network/index.html',
                           papers=papers,
                           selected_paper=selected_paper,
                           results=results,
                           selected_id=paper_id)