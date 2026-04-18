"""
Load seed data from CSV files into PostgreSQL.
Run this after creating the database and running schema.sql.

Usage:
    python load_from_csv.py
"""

import csv
import os
from datetime import datetime
from app import create_app
from models import db

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')


def load_csv(filename):
    """Read a CSV file and return list of dicts."""
    filepath = os.path.join(DATA_DIR, filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return list(reader)


def seed_all():
    app = create_app()
    with app.app_context():
        from sqlalchemy import text

        print("Loading seed data into PostgreSQL...")

        # 1. Venues
        rows = load_csv('venues.csv')
        for r in rows:
            db.session.execute(text(
                "INSERT INTO venue (venue_id, name, type, publisher, country) "
                "VALUES (:vid, :name, :type, :pub, :country) ON CONFLICT DO NOTHING"
            ), {'vid': int(r['venue_id']), 'name': r['name'], 'type': r['type'],
                'pub': r['publisher'], 'country': r['country']})
        print(f"  Loaded {len(rows)} venues")

        # 2. Authors
        rows = load_csv('authors.csv')
        for r in rows:
            db.session.execute(text(
                "INSERT INTO author (author_id, first_name, last_name, email, affiliation) "
                "VALUES (:aid, :fn, :ln, :email, :aff) ON CONFLICT DO NOTHING"
            ), {'aid': int(r['author_id']), 'fn': r['first_name'], 'ln': r['last_name'],
                'email': r['email'] or None, 'aff': r['affiliation']})
        print(f"  Loaded {len(rows)} authors")

        # 3. Papers
        rows = load_csv('papers.csv')
        for r in rows:
            db.session.execute(text(
                "INSERT INTO paper (paper_id, title, abstract, pub_year, doi, citation_count, venue_id) "
                "VALUES (:pid, :title, :abstract, :year, :doi, :cc, :vid) ON CONFLICT DO NOTHING"
            ), {'pid': int(r['paper_id']), 'title': r['title'], 'abstract': r['abstract'],
                'year': int(r['pub_year']), 'doi': r['doi'] or None,
                'cc': int(r['citation_count']), 'vid': int(r['venue_id']) if r['venue_id'] else None})
        print(f"  Loaded {len(rows)} papers")

        # 4. Paper-Author links
        rows = load_csv('paper_authors.csv')
        for r in rows:
            db.session.execute(text(
                "INSERT INTO paper_author (paper_id, author_id, author_order) "
                "VALUES (:pid, :aid, :ord) ON CONFLICT DO NOTHING"
            ), {'pid': int(r['paper_id']), 'aid': int(r['author_id']), 'ord': int(r['author_order'])})
        print(f"  Loaded {len(rows)} paper-author links")

        # 5. Citations
        rows = load_csv('citations.csv')
        for r in rows:
            db.session.execute(text(
                "INSERT INTO citation (citing_paper_id, cited_paper_id) "
                "VALUES (:citing, :cited) ON CONFLICT DO NOTHING"
            ), {'citing': int(r['citing_paper_id']), 'cited': int(r['cited_paper_id'])})
        print(f"  Loaded {len(rows)} citation links")

        # 6. Users
        rows = load_csv('users.csv')
        for r in rows:
            db.session.execute(text(
                'INSERT INTO "user" (user_id, username, email, password_hash, full_name, affiliation) '
                "VALUES (:uid, :uname, :email, :pw, :fn, :aff) ON CONFLICT DO NOTHING"
            ), {'uid': int(r['user_id']), 'uname': r['username'], 'email': r['email'],
                'pw': r['password_hash'], 'fn': r['full_name'], 'aff': r['affiliation']})
        print(f"  Loaded {len(rows)} users")

        # 7. Reading Lists
        rows = load_csv('reading_lists.csv')
        for r in rows:
            db.session.execute(text(
                "INSERT INTO reading_list (list_id, name, description, is_public, owner_id) "
                "VALUES (:lid, :name, :desc, :pub, :oid) ON CONFLICT DO NOTHING"
            ), {'lid': int(r['list_id']), 'name': r['name'], 'desc': r['description'],
                'pub': r['is_public'].lower() == 'true', 'oid': int(r['owner_id'])})
        print(f"  Loaded {len(rows)} reading lists")

        # 8. List-Paper links
        rows = load_csv('list_papers.csv')
        for r in rows:
            db.session.execute(text(
                "INSERT INTO list_paper (list_id, paper_id) "
                "VALUES (:lid, :pid) ON CONFLICT DO NOTHING"
            ), {'lid': int(r['list_id']), 'pid': int(r['paper_id'])})
        print(f"  Loaded {len(rows)} list-paper links")

        # 9. User Library
        rows = load_csv('user_library.csv')
        for r in rows:
            db.session.execute(text(
                "INSERT INTO user_library (user_id, paper_id, notes) "
                "VALUES (:uid, :pid, :notes) ON CONFLICT DO NOTHING"
            ), {'uid': int(r['user_id']), 'pid': int(r['paper_id']), 'notes': r['notes']})
        print(f"  Loaded {len(rows)} user library entries")

        # Update sequences so new inserts get correct IDs
        for table, col in [('venue', 'venue_id'), ('author', 'author_id'),
                           ('paper', 'paper_id'), ('"user"', 'user_id'),
                           ('reading_list', 'list_id')]:
            db.session.execute(text(
                f"SELECT setval(pg_get_serial_sequence('{table.replace(chr(34),'')}', '{col}'), "
                f"COALESCE((SELECT MAX({col}) FROM {table}), 1))"
            ))

        db.session.commit()
        print("\nAll seed data loaded successfully!")


if __name__ == '__main__':
    seed_all()
