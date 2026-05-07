import json
from scraper.driver import get_driver
from scraper.fetch_jobs import get_job_links, load_job_page
from parser.job_parser import parse_job
from storage.save_csv import save_job

def load_keywords():
    with open("config/keywords.json") as f:
        return json.load(f)["keywords"]

def main():
    print("Starting scraper...")

    driver = get_driver()
    keywords = load_keywords()

    for keyword in keywords:
        print("\nSearching:", keyword)

        links = get_job_links(driver, keyword)

        for link in links:
            print("Visiting:", link)

            html = load_job_page(driver, link)

            job = parse_job(html)

            print(job["title"])
            print(job["skills"])

            save_job(job)

    driver.quit()

if __name__ == "__main__":
    main()