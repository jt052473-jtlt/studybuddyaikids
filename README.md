# StudyBuddy AI Kids (Grades K-12 Global Edition)

Enterprise-grade, COPPA-compliant voice-interactive learning platform designed for K-12 students worldwide. Features 9 plushie companions, dynamic voice state machine with age-band tuning, pure Web Audio API sound synthesis, One UI 8.5 design system, multilingual localization, and interactive gamified rewards.

---

## Single-Server Delivery Architecture

> **Architecture Note:**
> This platform uses a unified single-server delivery strategy. Running `python3 backend/server.py` (or `node backend/server.js`) serves both the REST API endpoints (`/api/*`) and all frontend assets (`/`, `/src/*`, `/data/*`).
> 
> *Do NOT run `vite` in `frontend/` alongside it — that is an unused, conflicting delivery path. The `"start": "vite"` script in `frontend/package.json` is left in place as a pending decision for future evaluation, not a finished migration to Vite.*

---

## Quick Start

Start the server on port 10000:
```bash
python3 backend/server.py
```
Or with Node.js:
```bash
cd backend && npm install && npm start
```

Access the application in your browser at:
`http://localhost:10000`
