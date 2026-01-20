from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
from bs4 import BeautifulSoup
import os

def scrape_copy_texts(target_url, icc_code):
    options = Options()
    # options.add_argument("--headless")  # Enable headless mode
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    try:
        # Step 1: Sign-in Process
        login_url = "https://codes.iccsafe.org/login"
        driver.get(login_url)
        driver.implicitly_wait(10)

        email_field = driver.find_element(By.ID, "emailAddress")
        email_field.send_keys("shivanshnh@gmail.com")
        password_field = driver.find_element(By.ID, "password")
        password_field.send_keys("temp_pass_1_BW")

        accept_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-tid='banner-accept']"))
        )
        accept_button.click()

        sign_in_button_xpath = "/html/body/div[3]/div/div/main/div/div/div[2]/div/div/div[2]/div[1]/form/div[4]/div/button"
        sign_in_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, sign_in_button_xpath))
        )
        sign_in_button.click()
        time.sleep(5)

        # Step 2: Navigate to the target page
        driver.get(target_url)
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div.mt-2.section-action-buttons.disable-selection"))
        )

        time.sleep(2)

        html_content = driver.page_source
        soup = BeautifulSoup(html_content, "html.parser")
        pretty_html = soup.prettify()

        with open(f"IMC_Temp.html_scraped_page.html", "w", encoding="utf-8") as file:
            file.write(pretty_html)

        # Find all <a> tags where href="javascript:void(0);"
        a_tags = driver.find_elements(By.XPATH, "//a[@href='javascript:void(0);']")

        # Filter and process only <a> tags with text starting with "Chapter"
        links = []

        for index, a_tag in enumerate(a_tags):
            link_text = a_tag.text.strip()  # Get the visible text inside the <a> tag
            if link_text.startswith("Chapter"):  # Check if text starts with "Chapter"
                # Click the link
                a_tag.click()

                # Wait for the page to load or perform the desired actions
                time.sleep(0.5)

                current_url = driver.current_url
                links.append(current_url)
    finally:
        driver.quit()

    return links


# Example usage
icc_codes = [
    "IBC_2018"
]

icc_links = [
    "https://codes.iccsafe.org/content/IBC2018P6/chapter-1-scope-and-administration"
]

directory = "ICC_Links"
for i in range(len(icc_codes)):
    extracted_urls = scrape_copy_texts(icc_links[i], icc_codes[i])

    file_path = os.path.join(directory, f"{icc_codes[i]}_Links.txt")
    with open(file_path, "w") as file:
        for url in extracted_urls:
            file.write(url + '\n')