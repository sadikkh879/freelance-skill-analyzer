from bs4 import BeautifulSoup
import re
from datetime import datetime, timedelta

def clean_skills(raw_skills):
    cleaned = []
    for skill in raw_skills:
        if re.match(r'^\+\s*\d+', skill):
            continue
        if re.search(r'\d+\s*more', skill, re.IGNORECASE):
            continue
        skill = skill.strip()
        if not skill or len(skill) > 50:
            continue
        if skill not in cleaned:
            cleaned.append(skill)
    return cleaned

def parse_posted_date(raw_text):
    """Convert relative Upwork date text to exact date or date range."""
    today = datetime.today()
    text = raw_text.lower()

    # Remove noise like "worldwide", "posted", extra spaces
    text = re.sub(r'worldwide', '', text)
    text = re.sub(r'posted', '', text)
    text = text.strip()

    # "just now" or "minutes ago" or "X minutes ago" or "X hours ago"
    if re.search(r'(just now|minute|hour)', text):
        return today.strftime("%Y-%m-%d")

    # "yesterday"
    if "yesterday" in text:
        return (today - timedelta(days=1)).strftime("%Y-%m-%d")

    # "X days ago"
    match = re.search(r'(\d+)\s*day', text)
    if match:
        days = int(match.group(1))
        return (today - timedelta(days=days)).strftime("%Y-%m-%d")

    # "X weeks ago"
    match = re.search(r'(\d+)\s*week', text)
    if match:
        weeks = int(match.group(1))
        start = today - timedelta(weeks=weeks)
        end = start + timedelta(days=6)
        return f"{start.strftime('%Y-%m-%d')} to {end.strftime('%Y-%m-%d')}"

    # "last week"
    if "last week" in text:
        start = today - timedelta(days=today.weekday() + 7)
        end = start + timedelta(days=6)
        return f"{start.strftime('%Y-%m-%d')} to {end.strftime('%Y-%m-%d')}"

    # "X months ago"
    match = re.search(r'(\d+)\s*month', text)
    if match:
        months = int(match.group(1))
        approx_date = today - timedelta(days=months * 30)
        return approx_date.strftime("%Y-%m-%d")

    # "last month"
    if "last month" in text:
        first_day = today.replace(day=1) - timedelta(days=1)
        start = first_day.replace(day=1)
        return f"{start.strftime('%Y-%m-%d')} to {first_day.strftime('%Y-%m-%d')}"

    # Fallback — return raw text if nothing matched
    return raw_text.strip()

def parse_job(html, job_url=""):
    soup = BeautifulSoup(html, "html.parser")

    # 1. Title
    title_tag = soup.find("h1")
    title = title_tag.text.strip() if title_tag else ""

    # 2. Description
    description = ""
    desc_tag = soup.find("div", {"data-test": "Description"})
    if desc_tag:
        p_tag = desc_tag.find("p")
        description = p_tag.text.strip() if p_tag else desc_tag.text.strip()

    # 3. Skills
    skills = []
    skills_sections = soup.find_all("div", class_="skills-list mt-3")
    for section in skills_sections:
        for tag in section.find_all(["span", "a"]):
            text = tag.text.strip()
            if text:
                skills.append(text)
    skills = clean_skills(skills)

    # 4. Posted Date — convert to exact date
    posted_date = ""
    posted_div = soup.find("div", class_=lambda c: c and "posted-on-line" in c)
    if posted_div:
        raw_date = posted_div.get_text(separator=" ").strip()
        raw_date = " ".join(raw_date.split())
        posted_date = parse_posted_date(raw_date)

    return {
        "title": title,
        "description": description,
        "skills": skills,
        "posted_date": posted_date,
        "job_url": job_url
    }