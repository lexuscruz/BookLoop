PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE COLLATE NOCASE,
    password TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'student' CHECK (role IN ('student', 'admin'))
);

CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL CHECK (length(title) BETWEEN 1 AND 100),
    author TEXT NOT NULL,
    genre TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    creator_id INTEGER NOT NULL REFERENCES users(id),
    archived INTEGER NOT NULL DEFAULT 0 CHECK (archived IN (0, 1)),
    UNIQUE (title, author)
);

CREATE TABLE IF NOT EXISTS copies (
    id INTEGER PRIMARY KEY,
    book_id INTEGER NOT NULL REFERENCES books(id),
    owner_id INTEGER NOT NULL REFERENCES users(id),
    condition TEXT NOT NULL CHECK (condition IN ('Nuevo', 'Bueno', 'Usado')),
    status TEXT NOT NULL DEFAULT 'available'
        CHECK (status IN ('available', 'loaned', 'archived'))
);

CREATE TABLE IF NOT EXISTS requests (
    id INTEGER PRIMARY KEY,
    copy_id INTEGER NOT NULL REFERENCES copies(id),
    borrower_id INTEGER NOT NULL REFERENCES users(id),
    status TEXT NOT NULL DEFAULT 'pending'
        CHECK (status IN ('pending', 'approved', 'rejected')),
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE UNIQUE INDEX IF NOT EXISTS one_pending_request
    ON requests(copy_id, borrower_id)
    WHERE status = 'pending';

CREATE TABLE IF NOT EXISTS loans (
    id INTEGER PRIMARY KEY,
    request_id INTEGER NOT NULL UNIQUE REFERENCES requests(id),
    copy_id INTEGER NOT NULL REFERENCES copies(id),
    borrower_id INTEGER NOT NULL REFERENCES users(id),
    delivered_at TEXT NOT NULL,
    due_at TEXT NOT NULL CHECK (due_at >= delivered_at),
    returned_at TEXT CHECK (returned_at IS NULL OR returned_at >= delivered_at)
);

CREATE UNIQUE INDEX IF NOT EXISTS one_active_loan
    ON loans(copy_id)
    WHERE returned_at IS NULL;

CREATE TABLE IF NOT EXISTS login_attempts (
    email TEXT PRIMARY KEY,
    failures INTEGER NOT NULL,
    last_attempt INTEGER NOT NULL
);
