-- CampusFlow Documents PostgreSQL Schema
CREATE TABLE IF NOT EXISTS documents (
    doc_id TEXT PRIMARY KEY,
    student_id TEXT NOT NULL,
    doc_type TEXT NOT NULL,
    s3_key TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS transcript_requests (
    request_id TEXT PRIMARY KEY,
    student_id TEXT NOT NULL,
    official BOOLEAN NOT NULL DEFAULT TRUE,
    status TEXT NOT NULL DEFAULT 'issued',
    requested_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS audit_downloads (
    download_id TEXT PRIMARY KEY,
    doc_id TEXT NOT NULL REFERENCES documents(doc_id),
    actor TEXT NOT NULL,
    downloaded_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
