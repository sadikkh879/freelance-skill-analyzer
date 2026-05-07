SKILL_MAP = {
    "js": "javascript",
    "react.js": "react",
    "nodejs": "node.js"
}

def normalize_skills(skills):
    normalized = []
    for skill in skills:
        skill = skill.lower()
        normalized.append(SKILL_MAP.get(skill, skill))
    return list(set(normalized))