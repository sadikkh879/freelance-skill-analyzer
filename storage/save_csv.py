import csv
import os
import json

CSV_PATH = "data/jobs.csv"
JSON_PATH = "data/jobs.json"

def save_job(job):
    # Clean the job data first
    cleaned_job = {
        "title": job["title"].strip(),
        "description": job["description"].strip(),
        "skills": [s.strip() for s in job["skills"] if s.strip()]
    }

    # ── Save to CSV ──────────────────────────────────────
    file_exists = os.path.isfile(CSV_PATH)
    with open(CSV_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, quoting=csv.QUOTE_ALL)
        if not file_exists:
            writer.writerow(["title", "description", "skills"])
        writer.writerow([
            cleaned_job["title"],
            cleaned_job["description"],
            ", ".join(cleaned_job["skills"])  # human-readable in CSV
        ])

    # ── Save to JSON ─────────────────────────────────────
    existing = []
    if os.path.isfile(JSON_PATH):
        with open(JSON_PATH, "r", encoding="utf-8") as f:
            try:
                existing = json.load(f)
            except json.JSONDecodeError:
                existing = []

    existing.append(cleaned_job)

    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(existing, f, indent=2, ensure_ascii=False)