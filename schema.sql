-- Research Paper and Citation Manager
-- PostgreSQL Schema
-- Dhanush Nagarajan (002932859)

-- Drop tables in reverse dependency order
DROP TABLE IF EXISTS list_paper CASCADE;
DROP TABLE IF EXISTS user_library CASCADE;
DROP TABLE IF EXISTS citation CASCADE;
DROP TABLE IF EXISTS paper_author CASCADE;
DROP TABLE IF EXISTS reading_list CASCADE;
DROP TABLE IF EXISTS paper CASCADE;
DROP TABLE IF EXISTS venue CASCADE;
DROP TABLE IF EXISTS author CASCADE;
DROP TABLE IF EXISTS "user" CASCADE;

-- ============================================================
-- 1. USER
-- ============================================================
CREATE TABLE "user" (
    user_id     SERIAL PRIMARY KEY,
    username    VARCHAR(80)  NOT NULL UNIQUE,
    email       VARCHAR(120) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    full_name   VARCHAR(150) NOT NULL,
    affiliation VARCHAR(200),
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================
-- 2. AUTHOR
-- ============================================================
CREATE TABLE author (
    author_id   SERIAL PRIMARY KEY,
    first_name  VARCHAR(100) NOT NULL,
    last_name   VARCHAR(100) NOT NULL,
    email       VARCHAR(120),
    affiliation VARCHAR(200)
);

-- ============================================================
-- 3. VENUE
-- ============================================================
CREATE TABLE venue (
    venue_id    SERIAL PRIMARY KEY,
    name        VARCHAR(300) NOT NULL,
    type        VARCHAR(50)  NOT NULL CHECK (type IN ('journal', 'conference', 'preprint', 'workshop')),
    publisher   VARCHAR(200),
    country     VARCHAR(100)
);

-- ============================================================
-- 4. PAPER
-- ============================================================
CREATE TABLE paper (
    paper_id       SERIAL PRIMARY KEY,
    title          VARCHAR(500) NOT NULL,
    abstract       TEXT,
    pub_year       INTEGER NOT NULL CHECK (pub_year >= 1900 AND pub_year <= 2100),
    doi            VARCHAR(200),
    citation_count INTEGER DEFAULT 0 CHECK (citation_count >= 0),
    venue_id       INTEGER REFERENCES venue(venue_id) ON DELETE SET NULL
);

-- ============================================================
-- 5. READING LIST
-- ============================================================
CREATE TABLE reading_list (
    list_id     SERIAL PRIMARY KEY,
    name        VARCHAR(200) NOT NULL,
    description TEXT,
    is_public   BOOLEAN DEFAULT FALSE,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    owner_id    INTEGER NOT NULL REFERENCES "user"(user_id) ON DELETE CASCADE
);

-- ============================================================
-- Junction Table: PAPER_AUTHOR
-- ============================================================
CREATE TABLE paper_author (
    paper_id     INTEGER NOT NULL REFERENCES paper(paper_id) ON DELETE CASCADE,
    author_id    INTEGER NOT NULL REFERENCES author(author_id) ON DELETE CASCADE,
    author_order INTEGER NOT NULL DEFAULT 1,
    PRIMARY KEY (paper_id, author_id)
);

-- ============================================================
-- Junction Table: CITATION
-- ============================================================
CREATE TABLE citation (
    citing_paper_id INTEGER NOT NULL REFERENCES paper(paper_id) ON DELETE CASCADE,
    cited_paper_id  INTEGER NOT NULL REFERENCES paper(paper_id) ON DELETE CASCADE,
    PRIMARY KEY (citing_paper_id, cited_paper_id),
    CHECK (citing_paper_id <> cited_paper_id)
);

-- ============================================================
-- Junction Table: USER_LIBRARY
-- ============================================================
CREATE TABLE user_library (
    user_id   INTEGER NOT NULL REFERENCES "user"(user_id) ON DELETE CASCADE,
    paper_id  INTEGER NOT NULL REFERENCES paper(paper_id) ON DELETE CASCADE,
    saved_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    notes     TEXT,
    PRIMARY KEY (user_id, paper_id)
);

-- ============================================================
-- Junction Table: LIST_PAPER
-- ============================================================
CREATE TABLE list_paper (
    list_id   INTEGER NOT NULL REFERENCES reading_list(list_id) ON DELETE CASCADE,
    paper_id  INTEGER NOT NULL REFERENCES paper(paper_id) ON DELETE CASCADE,
    added_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (list_id, paper_id)
);

-- Indexes for performance
CREATE INDEX idx_paper_venue ON paper(venue_id);
CREATE INDEX idx_paper_year ON paper(pub_year);
CREATE INDEX idx_reading_list_owner ON reading_list(owner_id);
CREATE INDEX idx_citation_citing ON citation(citing_paper_id);
CREATE INDEX idx_citation_cited ON citation(cited_paper_id);
CREATE INDEX idx_paper_author_paper ON paper_author(paper_id);
CREATE INDEX idx_paper_author_author ON paper_author(author_id);
