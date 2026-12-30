# CampusFlow Document & Transcript Service (`edu-documents`)

Stores official transcripts, syllabi, and degree certificates in S3/MinIO with PostgreSQL metadata and pre-signed downloads.

## Integrations
- **Database:** PostgreSQL (`sql/schema.sql`)
- **File Storage:** S3 / MinIO (`campusflow-docs` bucket)
- **HTTP Dependencies:** `edu-billing` (`GET /holds/{student_id}`), `edu-campus` (`GET /courses`)
- **Kafka Consumed:** `grade.posted` (invalidates cached transcript PDF)
