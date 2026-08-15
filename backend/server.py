#!/usr/bin/env python3
"""
StudyBuddy AI Kids - Python Backend Server
Serves static frontend SPA files, frontend/src, backend/data, and API endpoints (/api/directory, /api/questions, /api/evaluate).
Zero external dependencies required.
"""

import http.server
import socketserver
import json
import os
import urllib.parse
import random

PORT = int(os.environ.get("PORT", 10000))
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
FRONTEND_PUBLIC = os.path.normpath(os.path.join(BASE_DIR, "..", "frontend", "public"))
FRONTEND_SRC = os.path.normpath(os.path.join(BASE_DIR, "..", "frontend", "src"))

class StudyBuddyHandler(http.server.BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        print(f"[{self.log_date_time_string()}] {format % args}")

    def do_OPTIONS(self):
        self.send_response(200)
        self._set_cors_headers()
        self.end_headers()

    def _set_cors_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("X-COPPA-Compliant", "true")

    def _send_json(self, data, status=200):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self._set_cors_headers()
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if path == "/api/directory":
            self.handle_get_directory()
        elif path == "/api/questions":
            self.handle_get_questions(parsed.query)
        elif path == "/api/health":
            self._send_json({"status": "ok", "service": "StudyBuddy AI Kids Python Server"})
        elif path.startswith("/src/"):
            rel_path = path[5:]
            filepath = os.path.join(FRONTEND_SRC, rel_path)
            self.serve_file(filepath)
        elif path.startswith("/data/"):
            rel_path = path[6:]
            filepath = os.path.join(DATA_DIR, rel_path)
            self.serve_file(filepath)
        elif path == "/favicon.svg":
            filepath = os.path.join(FRONTEND_PUBLIC, "favicon.svg")
            self.serve_file(filepath)
        elif path.startswith("/api/"):
            self._send_json({"error": "Endpoint not found"}, status=404)
        else:
            filepath = os.path.join(FRONTEND_PUBLIC, "index.html")
            self.serve_file(filepath)

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api/evaluate":
            content_length = int(self.headers.get('Content-Length', 0))
            body_bytes = self.rfile.read(content_length)
            try:
                payload = json.loads(body_bytes.decode('utf-8'))
            except Exception:
                payload = {}
            self.handle_evaluate(payload)
        else:
            self._send_json({"error": "Endpoint not found"}, status=404)

    def handle_get_directory(self):
        plushies_file = os.path.join(DATA_DIR, "plushies.json")
        rewards_file = os.path.join(DATA_DIR, "rewards.json")
        loc_dir = os.path.join(DATA_DIR, "localization")

        plushies = []
        rewards = {}
        localizations = {}

        if os.path.exists(plushies_file):
            with open(plushies_file, "r", encoding="utf-8") as f:
                plushies = json.load(f)

        if os.path.exists(rewards_file):
            with open(rewards_file, "r", encoding="utf-8") as f:
                rewards = json.load(f)

        if os.path.exists(loc_dir):
            for file in os.listdir(loc_dir):
                if file.endswith(".json"):
                    lang_key = file.replace(".json", "")
                    with open(os.path.join(loc_dir, file), "r", encoding="utf-8") as f:
                        localizations[lang_key] = json.load(f)

        self._send_json({
            "success": True,
            "data": {
                "plushies": plushies,
                "rewards": rewards,
                "localizations": localizations,
                "gradeBands": [
                    { "key": "elementary_k5", "label": "Grades K-5 (Elementary)" },
                    { "key": "middle_68", "label": "Grades 6-8 (Middle School)" },
                    { "key": "high_912", "label": "Grades 9-12 (High School)" },
                    { "key": "gmas", "label": "GMAS Prep (Georgia Milestones)" }
                ],
                "subjects": ["math", "science", "reading", "history", "stem", "gmas"],
                "grades": {
                    "elementary_k5": ["1", "2", "3", "4", "5"],
                    "middle_68": ["6", "7", "8"],
                    "high_912": ["9", "10", "11", "12"],
                    "gmas": ["3", "4", "5", "6", "7", "8", "algebra1", "biology", "americanlit", "ushistory"]
                }
            }
        })

    def handle_get_questions(self, query_str):
        params = urllib.parse.parse_qs(query_str)
        raw_grade = params.get("grade", ["elementary_k5"])[0]
        subject = params.get("subject", ["math"])[0]
        lang = params.get("lang", ["en"])[0]

        questions = []

        # Handle GMAS subject or GMAS grade requests
        if subject.lower() == "gmas" or raw_grade.lower() == "gmas" or raw_grade.startswith("gmas_"):
            gmas_grade = raw_grade.replace("gmas_", "")
            target_file = f"grade{gmas_grade}.json" if gmas_grade in ["3","4","5","6","7","8"] else (f"{gmas_grade}.json" if gmas_grade != "gmas" else "grade5.json")
            gmas_path = os.path.join(DATA_DIR, "curriculum", "gmas", target_file)
            if os.path.exists(gmas_path):
                with open(gmas_path, "r", encoding="utf-8") as f:
                    questions.extend(json.load(f))
            else:
                gmas_dir = os.path.join(DATA_DIR, "curriculum", "gmas")
                if os.path.exists(gmas_dir):
                    for file in os.listdir(gmas_dir):
                        if file.endswith(".json"):
                            with open(os.path.join(gmas_dir, file), "r", encoding="utf-8") as f:
                                questions.extend(json.load(f))
        else:
            try:
                target_grade = int(raw_grade)
                folder = "elementary_k5" if target_grade <= 5 else ("middle_68" if target_grade <= 8 else "high_912")
                file_name = f"grade{target_grade}.json"
                file_path = os.path.join(DATA_DIR, "curriculum", folder, file_name)
                if os.path.exists(file_path):
                    with open(file_path, "r", encoding="utf-8") as f:
                        questions.extend(json.load(f))
            except ValueError:
                curr_dir = os.path.join(DATA_DIR, "curriculum", raw_grade)
                if os.path.exists(curr_dir):
                    for file in os.listdir(curr_dir):
                        if file.endswith(".json"):
                            with open(os.path.join(curr_dir, file), "r", encoding="utf-8") as f:
                                questions.extend(json.load(f))

        if subject and subject != "all":
            questions = [q for q in questions if q.get("subject", "").lower() == subject.lower()]

        self._send_json({
            "success": True,
            "count": len(questions),
            "grade": raw_grade,
            "subject": subject,
            "lang": lang,
            "questions": questions
        })

    def handle_evaluate(self, payload):
        q_id = payload.get("questionId")
        selected_answer = str(payload.get("selectedAnswer", "")).strip().lower()
        grade_band = payload.get("gradeBand", "elementary_k5")
        current_streak = int(payload.get("currentStreak", 0))

        questions = []
        for sub_dir in ["elementary_k5", "middle_68", "high_912", "gmas"]:
            curr_dir = os.path.join(DATA_DIR, "curriculum", sub_dir)
            if os.path.exists(curr_dir):
                for file in os.listdir(curr_dir):
                    if file.endswith(".json"):
                        with open(os.path.join(curr_dir, file), "r", encoding="utf-8") as f:
                            questions.extend(json.load(f))

        target_q = next((q for q in questions if q.get("id") == q_id), None)

        if not target_q:
            self._send_json({
                "success": True,
                "isCorrect": False,
                "feedback": "Question not found. Let's try another one!",
                "hint": None,
                "starsEarned": 0,
                "newStreak": 0,
                "mysteryBox": None
            })
            return

        correct_ans = str(target_q.get("answer", "")).strip().lower()
        is_correct = (selected_answer == correct_ans)

        if is_correct:
            new_streak = current_streak + 1
            stars_earned = 10 + (5 if new_streak >= 3 else 0)
            dialogue = "Awesome job! High five!"
            
            mystery_box = None
            if new_streak % 3 == 0 or random.random() < 0.3:
                mystery_box = {
                    "tier": "Epic Box",
                    "starBonus": 25,
                    "sticker": {
                        "id": "stk_golden_crown",
                        "name": "Wisdom Crown",
                        "tier": "Epic",
                        "icon": "👑",
                        "description": "Achieved a great learning streak!"
                    }
                }

            self._send_json({
                "success": True,
                "isCorrect": True,
                "feedback": f"{dialogue} {target_q.get('explanation', '')}",
                "hint": None,
                "starsEarned": stars_earned,
                "newStreak": new_streak,
                "mysteryBox": mystery_box
            })
        else:
            self._send_json({
                "success": True,
                "isCorrect": False,
                "feedback": "Good effort! Let's examine the question hint and try again.",
                "hint": target_q.get("hint", "Take another look at the question options!"),
                "starsEarned": 0,
                "newStreak": 0,
                "mysteryBox": None
            })

    def serve_file(self, filepath):
        if not os.path.exists(filepath) or os.path.isdir(filepath):
            self.send_error(404, "File Not Found")
            return

        ext = os.path.splitext(filepath)[1].lower()
        mime_types = {
            ".html": "text/html; charset=utf-8",
            ".js": "text/javascript; charset=utf-8",
            ".css": "text/css; charset=utf-8",
            ".json": "application/json; charset=utf-8",
            ".svg": "image/svg+xml",
            ".png": "image/png",
            ".jpg": "image/jpeg"
        }
        content_type = mime_types.get(ext, "application/octet-stream")

        with open(filepath, "rb") as f:
            content = f.read()

        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self._set_cors_headers()
        self.end_headers()
        self.wfile.write(content)

if __name__ == "__main__":
    print(f"🚀 StudyBuddy AI Kids Python Server starting on http://localhost:{PORT}")
    server = socketserver.TCPServer(("", PORT), StudyBuddyHandler)
    server.serve_forever()
