from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import pandas as pd
import time
import csv
import json


# Task 2

li_class = "cp-search-result-item"
title_class = "title-content"
author_link = "author-link"  # Some books do have multiple authors, so you'll have to handle that case.
type_year = "display-info-primary"


# Task 3


def setup_driver(headless=False):
    chrome_options = Options()
    if headless:
        chrome_options.add_argument("--headless")

    driver = webdriver.Chrome(options=chrome_options)
    return driver


def scrape_data():
    driver = setup_driver()

    wait = WebDriverWait(driver, 10)

    main_url = "https://durhamcounty.bibliocommons.com/v2/search"
    query = "learning%20spanish"
    results = []
    max_page = 3
    page_num = 1

    while page_num <= max_page:
        if page_num == 1:
            url = f"{main_url}?query={query}&searchType=smart"
        else:
            url = f"{main_url}?query={query}&searchType=smart&page={page_num}"

        print(f"Scraping page {page_num}: {url}")
        driver.get(url)

        try:
            wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, li_class)))
            time.sleep(2)

        except Exception as e:
            print(f"No result found on page {page_num}")
            break

        items = driver.find_elements(By.CLASS_NAME, f"{li_class}")
        print(items)

        if len(items) == 0:
            print("No items found")
            break
        for item in items:
            try:
                title = item.find_element(By.CLASS_NAME, title_class).text.strip()
                authors = [
                    author.text.strip()
                    for author in item.find_elements(By.CLASS_NAME, author_link)
                ]
                author_text = "; ".join(authors) if authors else "Unknown author"
                format_year = item.find_element(By.CLASS_NAME, type_year).text.strip()

                data = {
                    "Title": title,
                    "Author": author_text,
                    "Format-Year": format_year,
                    "Page": page_num,
                }

                results.append(data)

                print(results)
            except Exception as e:
                print("Operation failed")
                print(f"Exception {type(e).__name__} {e}")
                continue

        page_num += 1
        time.sleep(2)
    driver.quit()

    # Task 4
    if results:
        df = pd.DataFrame(results)
        df.to_csv("get_books.csv", index=False, encoding="utf-8")
        print(df)

        with open("get_books.json", "w", encoding="utf-8") as jsonfile:
            json.dump(results, jsonfile, indent=2)


if __name__ == "__main__":
    data = scrape_data()
