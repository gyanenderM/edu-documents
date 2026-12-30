"""S3/MinIO storage helper with intentional demo gaps.

INTENTIONAL GAPS (vs docs/document-policies.md):
1. POL-DOC-02: Pre-signed URL expiry must not exceed 15 minutes (900 seconds).
   Current default is 7 days (604800 seconds).
2. Security Debt: build_s3_key() joins raw filename without path-traversal sanitization.
"""
from __future__ import annotations

BUCKET = "campusflow-docs"
CONSUMED_TOPICS = ["grade.posted"]
DEFAULT_PRESIGN_EXPIRY_S = 604800  # GAP POL-DOC-02: 7 days instead of max 900s (15 min)


def build_s3_key(student_id: str, filename: str) -> str:
    # SECURITY DEBT: path traversal risk if filename contains "../"
    return f"students/{student_id}/{filename}"


def create_signed_url(s3_key: str, expiry_s: int = DEFAULT_PRESIGN_EXPIRY_S) -> dict:
    return {
        "url": f"https://s3.campusflow.local/{BUCKET}/{s3_key}?expires={expiry_s}",
        "expires_in_s": expiry_s,
    }
