# edu-documents — New Features & Schema Evolution PRD

## Feature 1: Financial Hold Gate & Watermarked Unofficial Transcripts *(Must-Have)*
Block official transcripts when `edu-billing` reports `financial_hold=true`; optionally issue an unofficial watermarked copy by adding `watermark_status` to `documents`.

## Feature 2: Document Versioning & SHA-256 Verification Hash *(Must-Have)*
Add a `document_versions` table (`version_id`, `doc_id`, `version_no`, `s3_key`, `sha256_hash`, `created_at`) and invalidate stale cached PDFs whenever `grade.posted` arrives.

## Feature 3: Secure Pre-Signed Downloads & Audit Trail *(Must-Have)*
Cap signed URL expiry at `900s`, sanitize filenames against path traversal, and log every download in `audit_downloads`.
