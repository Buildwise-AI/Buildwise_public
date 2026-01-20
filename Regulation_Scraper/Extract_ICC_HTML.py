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
from config import scraped_html_directory
import sys

def get_chapter_clean_from_url(url, unique_chapter=True):
    """
    Extracts only the 'chapter-X' part from the URL.
    """
    if '/' in url:
        segments = url.split('/')
        for segment in segments:
            if segment.startswith('chapter-'):
                if not unique_chapter:
                    return segment

                if segment[9] == "-":
                    return segment[:9]
                else:
                    return segment[:10]
    return "unknown_chapter"

def write_html(driver, url, icc_code, unique_chapter=True):
    html_content = driver.page_source
    soup = BeautifulSoup(html_content, "html.parser")
    pretty_html = soup.prettify()

    main_dir = f"{scraped_html_directory}/{icc_code}"
    os.makedirs(main_dir, exist_ok=True)

    print(f"{icc_code}_{get_chapter_clean_from_url(url, unique_chapter)}.html")
    with open(f"{main_dir}/{icc_code}_{get_chapter_clean_from_url(url, unique_chapter)}.html", "w",
              encoding="utf-8") as file:
        file.write(pretty_html)

def extract_html(target_url, icc_code, one_chapter=False, unique_chapter=True):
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

        write_html(driver, target_url, icc_code, unique_chapter)

        if one_chapter:
            sys.exit(0)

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
                print(current_url)
                write_html(driver, current_url, icc_code, unique_chapter)

                time.sleep(0.5)
    finally:
        driver.quit()


link = "https://codes.iccsafe.org/content/IFC2018/chapter-1-scope-and-administration#IFC2018_Pt01_Ch01"
icc_code = "IFC_2018"
extract_html(link, icc_code, one_chapter=True, unique_chapter=True)