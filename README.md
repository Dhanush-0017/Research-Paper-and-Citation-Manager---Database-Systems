# Research Paper & Citation Manager

**Dhanush Nagarajan — 002932859**
**Database Course Project — Stage 4**

A full-stack web application for managing research papers, authors, venues, citations, and reading lists. Built with PostgreSQL, Flask, SQLAlchemy, and Bootstrap.

---

## Features

- **Full CRUD** for all 5 entities: User, Author, Venue, Paper, ReadingList
- **Junction table management**: Paper-Author links, Citations, User Library, List-Paper
- **Search & filter** papers by title, year, and venue
- **4 Reporting queries** using SQL JOIN and GROUP BY:
  1. Papers by Venue
  2. Most Cited Papers (Top 10)
  3. Papers by Author
  4. Papers by Year
- **User Library** with personal notes on saved papers
- **Reading Lists** with add/remove paper functionality
- **Citation Links** between papers (directed graph)
- **Pre-loaded dataset** of 15 landmark CS papers with realistic citation relationships

---

## Tech Stack

| Layer    | Technology                        |
|----------|-----------------------------------|
| Database | PostgreSQL                        |
| Backend  | Python 3, Flask, SQLAlchemy       |
| Frontend | HTML5, Bootstrap 5, Bootstrap Icons |
| Data     | CSV seed files + SQL seed script  |

---

## Setup Instructions

### 1. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 2. Create the PostgreSQL database

```bash
# Open psql terminal
psql -U postgres

# Inside psql:
CREATE DATABASE research_manager;
\q
```

### 3. Create tables

```bash
psql -U postgres -d research_manager -f schema.sql
```

### 4. Load seed data (choose one method)

**Option A — SQL file:**
```bash
psql -U postgres -d research_manager -f seed_all.sql
```

**Option B — Python script:**
```bash
python load_from_csv.py
```

### 5. Run the application

```bash
python app.py
```

Open your browser to: **http://localhost:5000**

---

## Database Configuration

By default the app connects to:
```
postgresql://postgres:postgres@localhost:5432/research_manager
```

To change this, set the `DATABASE_URL` environment variable:
```bash
export DATABASE_URL="postgresql://username:password@localhost:5432/research_manager"
```

---

## Project Structure

```
research_manager/
├── app.py                  # Main Flask application
├── models.py               # SQLAlchemy models (9 tables)
├── schema.sql              # PostgreSQL CREATE TABLE statements
├── seed_all.sql            # SQL seed data
├── load_from_csv.py        # Python CSV data loader
├── requirements.txt        # Python dependencies
├── routes/
│   ├── users.py            # User CRUD
│   ├── authors.py          # Author CRUD
│   ├── venues.py           # Venue CRUD
│   ├── papers.py           # Paper CRUD with author linking
│   ├── reading_lists.py    # Reading List CRUD + add/remove papers
│   ├── citations.py        # Citation link management
│   ├── user_library.py     # User library with notes
│   └── reports.py          # 4 reporting queries
├── templates/
│   ├── base.html           # Bootstrap layout with navigation
│   ├── index.html          # Dashboard with stats
│   ├── users/              # User templates (list, create, view, edit)
│   ├── authors/            # Author templates
│   ├── venues/             # Venue templates
│   ├── papers/             # Paper templates with search/filter
│   ├── reading_lists/      # Reading list templates
│   ├── citations/          # Citation templates
│   ├── user_library/       # Library templates
│   └── reports/            # Report templates
└── data/
    ├── venues.csv
    ├── authors.csv
    ├── papers.csv
    ├── paper_authors.csv
    ├── citations.csv
    ├── users.csv
    ├── reading_lists.csv
    ├── list_papers.csv
    └── user_library.csv
```

---

## Seed Data

The database is pre-loaded with 15 landmark computer science papers including:
- Attention Is All You Need (Vaswani et al., 2017)
- BERT (Devlin et al., 2019)
- Deep Residual Learning / ResNet (He et al., 2016)
- GPT-3 (Brown et al., 2020)
- MapReduce (Dean & Ghemawat, 2004)
- Dynamo (DeCandia et al., 2007)
- AlexNet (Krizhevsky et al., 2012)
- GANs (Goodfellow et al., 2014)
- And more...

With 25 authors, 10 venues, 3 demo users, 20 citation links, 3 reading lists, and 9 library entries.
