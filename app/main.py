"""CampusFlow Documents FastAPI entrypoint."""
from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel

from .storage import CONSUMED_TOPICS, build_s3_key, create_signed_url

SERVICE_NAME = "edu-documents"

app = FastAPI(title="CampusFlow Documents API", version="1.0.0")

DOCUMENTS: dict[str, dict] = {}
REQUESTS: list[dict] = []


class TranscriptIn(BaseModel):
    student_id: str
    filename: str = "official-transcript.pdf"
    official: bool = True


@app.get("/health")
def health():
    return {"ok": True, "service": SERVICE_NAME, "consumes": CONSUMED_TOPICS}


@app.post("/transcripts/request")
def request_transcript(body: TranscriptIn):
    # GAP POL-DOC-01: does NOT call edu-billing GET /holds/{student_id} before issuing official transcript.
    key = build_s3_key(body.student_id, body.filename)
    signed = create_signed_url(key)
    req = {"student_id": body.student_id, "official": body.official, "s3_key": key, "status": "issued", "download": signed}
    REQUESTS.append(req)
    # GAP POL-DOC-03: does NOT write to audit_downloads.
    return req


@app.get("/documents")
def list_documents():
    return list(DOCUMENTS.values())
