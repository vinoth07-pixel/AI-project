# College FAQ Helper

A web app that answers student questions from an approved college FAQ.

## Day 17 task: Unit U1

Build the web input and health surfaces.

- The `/` page accepts a question and shows validation feedback.
- `POST /api/ask` accepts JSON and returns `ok`, `answer`, `source`, and `mode`.
- `GET /health` returns `{"status": "ok"}`.
- Questions that are empty or longer than 300 letters are refused.

Status: Unit U1 implementation complete. FAQ search starts in Day 18.
