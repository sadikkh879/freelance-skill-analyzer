import json
import os
from scraper.driver import get_driver
from scraper.fetch_jobs import get_job_links, load_job_page
from parser.job_parser import parse_job
from storage.save_csv import save_job

def load_keywords():
    with open("config/keywords.json") as f:
        return json.load(f)["keywords"]

def main():
    os.makedirs("data", exist_ok=True)
    print("Starting scraper...")
    driver = get_driver()
    keywords = load_keywords()

    total_saved = 0
    total_skipped = 0

    for keyword in keywords:
        print(f"\nSearching: {keyword}")
        links = get_job_links(driver, keyword)

        for link in links:
            print(f"Visiting: {link}")
            html = load_job_page(driver, link)
            job = parse_job(html, job_url=link)
            print(f"  Title: {job['title']}")

            saved = save_job(job)
            if saved:
                total_saved += 1
                print(f"  [SAVED] {job['title']}")
            else:
                total_skipped += 1

    driver.quit()
    print(f"\nDone. Saved: {total_saved} | Skipped (duplicates): {total_skipped}")

if __name__ == "__main__":
    main()