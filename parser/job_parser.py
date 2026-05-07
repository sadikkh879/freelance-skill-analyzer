from bs4 import BeautifulSoup

def parse_job(html):
    soup = BeautifulSoup(html, "html.parser")

    # 1. Title
    title_tag = soup.find("h1")
    title = title_tag.text.strip() if title_tag else ""

    # 2. Description — exact selector from your inspection
    description = ""
    desc_tag = soup.find("div", {"data-test": "Description"})
    if desc_tag:
        p_tag = desc_tag.find("p")
        description = p_tag.text.strip() if p_tag else desc_tag.text.strip()

    # 3. Skills — exact selector from your inspection
    skills = []
    skills_div = soup.find("div", class_="skills-list mt-3")
    if skills_div:
        skill_tags = skills_div.find_all("span")
        for tag in skill_tags:
            text = tag.text.strip()
            if text and text not in skills:
                skills.append(text)

    return {
        "title": title,
        "description": description,
        "skills": skills
    }