# Implementation Notes
- City aliases were case-sensitive; normalized inputs before lookup.
- Experience extraction returned the last number; changed it to the minimum.
- Duplicate detection compared raw values; normalized company, title and city.
- Added search with city, role and fresher filters, sorted newest first.
- Built a FastAPI GET /jobs endpoint using the existing search logic.
- Discarded case-sensitive matching and unnecessary database complexity.
- Preserved all original tests and added 11 search and API tests.
- Local results: 14 passed, 0 failed; one HTTPX deprecation warning remains.
- Hidden tests are unverified; Render deployment and live search verified.
