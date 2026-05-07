from scraper.driver import get_driver

driver = get_driver()

driver.get("https://example.com")

print(driver.title)

input("Press Enter to close...")

driver.quit()