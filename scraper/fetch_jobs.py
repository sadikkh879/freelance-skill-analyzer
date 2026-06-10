import random
import time
from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://www.upwork.com/nx/search/jobs/?amount=1000-&hourly_rate=20-&sort=recency&page=9&per_page=50&q="

def get_job_links(driver, keyword, max_jobs=50):
    search_url = BASE_URL + keyword.replace(" ", "%20")
    print("Opening:", search_url)
    driver.get(search_url)
    try:
        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.TAG_NAME, "article"))
        )
        print("Job listings loaded.")
    except Exception as e:
        print("Timeout waiting for jobs:", e)
    time.sleep(5)
    soup = BeautifulSoup(driver.page_source, "html.parser")
    articles = soup.find_all("article")
    print(f"Found {len(articles)} article tags")
    job_links = []
    for article in articles:
        links = article.find_all("a", href=True)
        for link in links:
            href = link["href"]
            if "/jobs/" in href:
                full_link = "https://www.upwork.com" + href
                if full_link not in job_links:
                    job_links.append(full_link)
    print(f"Found {len(job_links)} job links")
    for link in job_links[:5]:
        print(link)
    return job_links[:max_jobs]

def load_job_page(driver, url):
    driver.get(url)
    time.sleep(random.uniform(4, 7))
    return driver.page_source