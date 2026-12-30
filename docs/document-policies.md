# CampusFlow Document & Transcript Policies

## POL-DOC-01 — Financial Hold Check for Official Transcripts
Before issuing an **official** transcript via `POST /transcripts/request`, `edu-documents` **must** query `edu-billing` (`GET /holds/{student_id}`). Students with an active financial hold must be blocked with `403`.

## POL-DOC-02 — Short-Lived Pre-Signed S3 URLs
Pre-signed download URLs **must expire within 15 minutes** (900 seconds maximum). Long-lived URLs are prohibited.

## POL-DOC-03 — Mandatory Download Audit Log
Every issued or downloaded transcript **must** write an immutable record to `audit_downloads`.

## POL-DOC-04 — Safe Object Storage Keys
Uploaded or generated filenames **must** be sanitized to prevent path traversal (`../`) across student prefixes in S3.
