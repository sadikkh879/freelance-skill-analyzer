import csv
import os
import json

CSV_PATH = "data/jobs.csv"
JSON_PATH = "data/jobs.json"

def is_duplicate(job_url):
    """Check if job URL already exists in JSON."""
    if not os.path.isfile(JSON_PATH):
        return False
    with open(JSON_PATH, "r", encoding="utf-8") as f:
        try:
            existing = json.load(f)
            return any(j.get("job_url") == job_url for j in existing)
        except json.JSONDecodeError:
            return False

def save_job(job):
    cleaned_job = {
        "title": job["title"].strip(),
        "description": job["description"].strip(),
        "skills": [s.strip() for s in job["skills"] if s.strip()],
        "posted_date": job.get("posted_date", "").strip(),
        "job_url": job.get("job_url", "").strip()
    }

    # ── Duplicate check ───────────────────────────────────
    if is_duplicate(cleaned_job["job_url"]):
        print(f"  [SKIP] Duplicate: {cleaned_job['title']}")
        return False

    # ── Save to CSV ──────────────────────────────────────
    file_exists = os.path.isfile(CSV_PATH)
    with open(CSV_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, quoting=csv.QUOTE_ALL)
        if not file_exists:
            writer.writerow(["title", "description", "skills", "posted_date", "job_url"])
        writer.writerow([
            cleaned_job["title"],
            cleaned_job["description"],
            ", ".join(cleaned_job["skills"]),
            cleaned_job["posted_date"],
            cleaned_job["job_url"]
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

    return True