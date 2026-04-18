"""
SQLAlchemy models for the Research Paper and Citation Manager.
Five core entities + four junction tables.
"""

from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

# ── Junction Tables (defined as Table objects for M:N relationships) ──

paper_author = db.Table(
    'paper_author',
    db.Column('paper_id', db.Integer, db.ForeignKey('paper.paper_id', ondelete='CASCADE'), primary_key=True),
    db.Column('author_id', db.Integer, db.ForeignKey('author.author_id', ondelete='CASCADE'), primary_key=True),
    db.Column('author_order', db.Integer, nullable=False, default=1)
)

citation = db.Table(
    'citation',
    db.Column('citing_paper_id', db.Integer, db.ForeignKey('paper.paper_id', ondelete='CASCADE'), primary_key=True),
    db.Column('cited_paper_id', db.Integer, db.ForeignKey('paper.paper_id', ondelete='CASCADE'), primary_key=True)
)

list_paper = db.Table(
    'list_paper',
    db.Column('list_id', db.Integer, db.ForeignKey('reading_list.list_id', ondelete='CASCADE'), primary_key=True),
    db.Column('paper_id', db.Integer, db.ForeignKey('paper.paper_id', ondelete='CASCADE'), primary_key=True),
    db.Column('added_at', db.DateTime, default=datetime.utcnow)
)


# ── Core Entity Models ──

class User(db.Model):
    __tablename__ = 'user'

    user_id       = db.Column(db.Integer, primary_key=True)
    username      = db.Column(db.String(80), unique=True, nullable=False)
    email         = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    full_name     = db.Column(db.String(150), nullable=False)
    affiliation   = db.Column(db.String(200))
    created_at    = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    reading_lists = db.relationship('ReadingList', backref='owner', lazy=True, cascade='all, delete-orphan')
    library_papers = db.relationship('Paper', secondary='user_library', backref='saved_by_users', lazy=True)

    def __repr__(self):
        return f'<User {self.username}>'


class Author(db.Model):
    __tablename__ = 'author'

    author_id   = db.Column(db.Integer, primary_key=True)
    first_name  = db.Column(db.String(100), nullable=False)
    last_name   = db.Column(db.String(100), nullable=False)
    email       = db.Column(db.String(120))
    affiliation = db.Column(db.String(200))

    # Relationships
    papers = db.relationship('Paper', secondary=paper_author, backref='authors', lazy=True)

    @property
    def full_name(self):
        return f'{self.first_name} {self.last_name}'

    def __repr__(self):
        return f'<Author {self.full_name}>'


class Venue(db.Model):
    __tablename__ = 'venue'

    venue_id  = db.Column(db.Integer, primary_key=True)
    name      = db.Column(db.String(300), nullable=False)
    type      = db.Column(db.String(50), nullable=False)
    publisher = db.Column(db.String(200))
    country   = db.Column(db.String(100))

    # Relationships
    papers = db.relationship('Paper', backref='venue', lazy=True)

    def __repr__(self):
        return f'<Venue {self.name}>'


class Paper(db.Model):
    __tablename__ = 'paper'

    paper_id       = db.Column(db.Integer, primary_key=True)
    title          = db.Column(db.String(500), nullable=False)
    abstract       = db.Column(db.Text)
    pub_year       = db.Column(db.Integer, nullable=False)
    doi            = db.Column(db.String(200))
    citation_count = db.Column(db.Integer, default=0)
    venue_id       = db.Column(db.Integer, db.ForeignKey('venue.venue_id', ondelete='SET NULL'))

    # Citation relationships
    cites = db.relationship(
        'Paper',
        secondary=citation,
        primaryjoin='Paper.paper_id == citation.c.citing_paper_id',
        secondaryjoin='Paper.paper_id == citation.c.cited_paper_id',
        backref='cited_by',
        lazy=True
    )

    def __repr__(self):
        return f'<Paper {self.title[:50]}>'


class ReadingList(db.Model):
    __tablename__ = 'reading_list'

    list_id     = db.Column(db.Integer, primary_key=True)
    name        = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    is_public   = db.Column(db.Boolean, default=False)
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)
    owner_id    = db.Column(db.Integer, db.ForeignKey('user.user_id', ondelete='CASCADE'), nullable=False)

    # Relationships
    papers = db.relationship('Paper', secondary=list_paper, backref='in_reading_lists', lazy=True)

    def __repr__(self):
        return f'<ReadingList {self.name}>'


class UserLibrary(db.Model):
    """Explicit model for user_library junction table (for notes field)."""
    __tablename__ = 'user_library'

    user_id  = db.Column(db.Integer, db.ForeignKey('user.user_id', ondelete='CASCADE'), primary_key=True)
    paper_id = db.Column(db.Integer, db.ForeignKey('paper.paper_id', ondelete='CASCADE'), primary_key=True)
    saved_at = db.Column(db.DateTime, default=datetime.utcnow)
    notes    = db.Column(db.Text)

    user  = db.relationship('User', backref=db.backref('library_entries', lazy=True))
    paper = db.relationship('Paper', backref=db.backref('library_entries', lazy=True))

    def __repr__(self):
        return f'<UserLibrary user={self.user_id} paper={self.paper_id}>'
