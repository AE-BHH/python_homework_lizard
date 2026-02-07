from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import json
import pandas as pd


driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))


def get_data():

    try:
        driver.get("https://owasp.org/www-project-top-ten/")
        print(driver.title)

        wait = WebDriverWait(driver, 5)

        driver.find_element(By.LINK_TEXT, "OWASP Top Ten 2025").click()
        print("Second page ...........")
        time.sleep(2)

        # element = driver.find_element(By.XPATH, "//ol")
        # elements = element.find_elements(By.XPATH, ".//li")

        # print(elements)
        data = []

        links = driver.find_elements(
            By.XPATH, '//div[@class="md-content"]/article/ol/li/a'
        )

        for list in links:
            title = list.text.strip()
            href = list.get_attribute("href")

            data.append((title, href))

            print(data)

    except Exception as e:
        print(f"Exception {type(e).__name__} {e}")

    finally:
        driver.quit()

    df = pd.DataFrame(data, columns=["Titles", "Links"])
    df.to_csv("owasp_top_10.csv", index=False, encoding="utf-8")
    print(df)


if __name__ == "__main__":
    owasp_top_10 = get_data()
