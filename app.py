"""
Research Paper and Citation Manager
Main Flask Application
Dhanush Nagarajan – 002932859
"""

import os
from flask import Flask, render_template
from models import db

def create_app():
    app = Flask(__name__)

    # ── Configuration ──
    app.config['SECRET_KEY'] = 'dev-secret-key-change-in-production'
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get(
        'DATABASE_URL',
        'postgresql+psycopg://postgres:postgres@localhost:5432/research_paper_db'
    )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # ── Initialize extensions ──
    db.init_app(app)

    # ── Register blueprints ──
    from routes.users import users_bp
    from routes.authors import authors_bp
    from routes.venues import venues_bp
    from routes.papers import papers_bp
    from routes.reading_lists import reading_lists_bp
    from routes.reports import reports_bp
    from routes.citations import citations_bp
    from routes.user_library import user_library_bp
    from routes.citation_network import citation_network_bp

    app.register_blueprint(users_bp)
    app.register_blueprint(authors_bp)
    app.register_blueprint(venues_bp)
    app.register_blueprint(papers_bp)
    app.register_blueprint(reading_lists_bp)
    app.register_blueprint(reports_bp)
    app.register_blueprint(citations_bp)
    app.register_blueprint(user_library_bp)
    app.register_blueprint(citation_network_bp)

    # ── Home page ──
    @app.route('/')
    def index():
        from models import Paper, Author, Venue, User, ReadingList
        stats = {
            'papers': Paper.query.count(),
            'authors': Author.query.count(),
            'venues': Venue.query.count(),
            'users': User.query.count(),
            'reading_lists': ReadingList.query.count(),
        }
        recent_papers = Paper.query.order_by(Paper.paper_id.desc()).limit(5).all()
        return render_template('index.html', stats=stats, recent_papers=recent_papers)

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
