# edu-documents — Architecture Design

- **PostgreSQL tables:** `documents`, `transcript_requests`, `audit_downloads`.
- **S3 / MinIO bucket:** `campusflow-docs`.
- **Dependencies:** calls `edu-billing` `GET /holds/{student_id}` and `edu-campus` `GET /courses`.
- **Kafka consumer:** subscribes to `grade.posted` to invalidate cached PDF transcripts.
