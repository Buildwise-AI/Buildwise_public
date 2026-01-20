from config import ibc_2018_scraped_html
import re
import sys
import os
from bs4 import BeautifulSoup, NavigableString, Tag
from config import scraped_html_directory, regulation_text_directory

def get_ibc_sections_reference_IFC():
    # Path to the HTML file
    icc_code = "IBC_2018"
    file_path = f"{ibc_2018_scraped_html}/IBC_2018_chapter-35.html"  # Replace with the actual file path

    # Read the HTML file
    with open(file_path, "r", encoding="utf-8") as f:
        html_content = f.read()

    # Parse HTML
    soup = BeautifulSoup(html_content, "html.parser")

    # Find the <p> element using its ID
    p_element = soup.find("p", id="text-id-24688191-30")

    # Extract and print all <span> text within the <p> element
    if p_element:
        spans = p_element.find_all("span")  # Get all span elements inside <p>

        counter = 0
        for span in spans:
            line = span.get_text(strip=True)
            if(line[0] == "9"):
                counter += 1
            print(span.get_text(strip=True))  # Print each span's text
        print(counter)
    else:
        print("No matching <p> element found.")

def natural_sort_key(value):
    """
    Convert the fire code section into a sortable tuple.
    This ensures numerical sorting while handling decimal-separated sections correctly.
    """
    return [int(part) if part.isdigit() else part for part in re.split(r'(\d+)', value) if part]

def sort_fire_codes(input_file, output_file):
    """Reads, sorts, and writes the sorted fire codes to a new file."""
    with open(input_file, "r", encoding="utf-8") as f:
        fire_codes = [line.strip() for line in f if line.strip()]  # Read and remove empty lines

    # Sort using the natural sorting key
    sorted_codes = sorted(fire_codes, key=natural_sort_key)

    # Write sorted codes to the output file
    with open(output_file, "w", encoding="utf-8") as f:
        for code in sorted_codes:
            f.write(code + "\n")

    print(f"Sorted fire codes saved to {output_file}")



