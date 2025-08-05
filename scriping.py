from webdriver_manager.chrome import ChromeDriverManager
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import csv

# Chrome ishga tushirish
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.linkedin.com/jobs/search/?keywords=python")

# Elementlar yuklanishini kutish
wait = WebDriverWait(driver, 15)
jobs = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "base-card")))

# Natijalarni CSV faylga yozish
with open("linkedin_jobs_selenium.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Job Title", "Company", "Location", "Date Posted", "Link"])

    for job in jobs:
        try:
            title = job.find_element(By.CLASS_NAME, "base-card__full-link").text.strip()
        except:
            title = ""

        try:
            company = job.find_element(By.CLASS_NAME, "hidden-nested-link").text.strip()
        except:
            company = ""

        try:
            location = job.find_element(By.CLASS_NAME, "job-search-card__location").text.strip()
        except:
            location = ""

        try:
            date_posted = job.find_element(By.CLASS_NAME, "job-search-card__listdate").text.strip()
        except:
            date_posted = ""

        try:
            link = job.find_element(By.CLASS_NAME, "base-card__full-link").get_attribute("href")
        except:
            link = ""

        writer.writerow([title, company, location, date_posted, link])

driver.quit()
print("✅ Ma'lumotlar 'linkedin_jobs_selenium.csv' fayliga to‘liq yozildi.")
