import sys
import re
import os
from bs4 import BeautifulSoup, NavigableString, Tag
from config import scraped_html_directory, regulation_text_directory, ibc_2018_scraped_html

# Set of HTML block-level elements
BLOCK_ELEMENTS = {
    "address", "article", "aside", "blockquote", "canvas", "dd", "div",
    "dl", "dt", "fieldset", "figcaption", "figure", "footer", "form",
    "h1", "h2", "h3", "h4", "h5", "h6", "header", "hr", "li", "main",
    "nav", "noscript", "ol", "p", "pre", "section", "table", "tfoot",
    "ul", "video"
}

# Global table counter
table_counter = -1

def get_html_files(directory):
    """Returns a list of .html files from the given directory."""
    return [f for f in os.listdir(directory) if f.endswith(".html")]

def is_block_element(tag_name: str) -> bool:
    """Return True if `tag_name` is typically treated as a block-level element in HTML."""
    return tag_name.lower() in BLOCK_ELEMENTS

def maybe_add_space(current_line: str, new_text: str) -> str:
    """
    Append `new_text` to `current_line`, ensuring a single space if needed.

    1. Collapse multiple internal whitespaces in `new_text` to one space.
    2. Trim leading and trailing spaces in `new_text`.
    3. If `current_line` is not empty and does NOT end with a space,
       then add one space before appending the new text.
    """
    new_text = re.sub(r"\s+", " ", new_text).strip()
    if not new_text:
        return current_line  # Nothing to add

    if current_line and not current_line.endswith(" "):
        current_line += " "

    current_line += new_text
    return current_line

def save_table_as_html(element, icc_code, chapter, is_table=False):
    """
    Saves a <figure class="table"> or a <table> element as an individual HTML file.
    If called from a <table> element, the filename is prefixed with "T_".
    """
    global table_counter
    table_counter += 1  # Increment table counter

    # Ensure "Tables" directory exists
    tables_dir = f"{regulation_text_directory}/{icc_code}_Tables"
    os.makedirs(tables_dir, exist_ok=True)

    chapter_tables_dir = f"{tables_dir}/{chapter}_Tables"
    os.makedirs(chapter_tables_dir, exist_ok=True)

    # Adjust filename prefix based on the element type
    prefix = "T_" if is_table else ""  # "T_" for <table>, nothing for <figure>
    table_filename = os.path.join(chapter_tables_dir, f"{prefix}table_{table_counter}.html")

    # Save table content as a standalone HTML file
    with open(table_filename, "w", encoding="utf-8") as f:
        f.write(str(element))

    # print(f"Saved table to: {table_filename}")


def extract_text_with_structure(node, icc_code, chapter, current_line="", lines=None):
    """
    Recursively traverse the DOM, extracting text while preserving
    a basic sense of spacing and structure:

      - Block-level elements => line break before and after their contents.
      - Inline elements => keep text on the same line (use maybe_add_space to avoid collisions).
      - <br> => immediate line break.
      - <img> => Adds "IMG: {link}" as a separate line.
      - <figure class="table"> => Saves to file and skips it.
    """
    if lines is None:
        lines = []

    # If the node is a text node
    if isinstance(node, NavigableString):
        current_line = maybe_add_space(current_line, str(node))
        return current_line, lines

    # Handle <sup> (superscript) and <sub> (subscript) properly
    if isinstance(node, Tag):
        tag_name = node.name.lower()

        # Detect a fraction structure: <sup> followed by "/" and <sub>
        if tag_name == "sup" and node.next_sibling and node.next_sibling.strip() == "/" and node.next_sibling.next_sibling and node.next_sibling.next_sibling.name == "sub":
            numerator = "".join(child.get_text(strip=True) for child in node.children)  # Get numerator
            denominator_tag = node.next_sibling.next_sibling  # The <sub> element
            denominator = "".join(child.get_text(strip=True) for child in denominator_tag.children)  # Get denominator

            # Ensure a space before the fraction if there's existing text
            if current_line and not current_line.endswith(" "):
                current_line += " "

            # Append the properly formatted fraction
            current_line += f"{numerator}/{denominator}"

            # Remove the "/" and <sub> from further processing
            node.next_sibling.extract()  # Removes the "/"
            node.next_sibling.extract()  # Removes the <sub> element after it

            return current_line, lines

        # Standard handling for standalone <sup> (not a fraction)
        elif tag_name == "sup":
            sup_text = "".join(child.get_text(strip=True) for child in node.children)

            # Ensure NO SPACE if the previous character is a letter or number
            if current_line and (current_line[-1].isalnum() or current_line[-1] in [")"]):
                current_line += f"^{sup_text}"
            else:
                current_line += f" ^{sup_text}"  # Add space if needed

            return current_line, lines

        # Standard handling for standalone <sub> (not a fraction)
        elif tag_name == "sub":
            # Prevent reprocessing if already handled in a fraction
            if node.previous_sibling and node.previous_sibling.strip() == "/":
                return current_line, lines  # Skip redundant subscript processing

            sub_text = "".join(child.get_text(strip=True) for child in node.children)

            # Ensure NO SPACE if the previous character is a letter or number
            if current_line and (current_line[-1].isalnum() or current_line[-1] in [")"]):
                current_line += f"_{sub_text}"
            else:
                current_line += f" _{sub_text}"  # Add space if needed

            return current_line, lines

        # Skip script and style tags entirely
        if tag_name in ["script", "style"]:
            return current_line, lines

        # A <br> tag => immediate line break
        if tag_name == "br":
            if current_line.strip():
                lines.append(current_line.strip())
            return "", lines

        # If it's an <img>, extract the 'src' and add it as "IMG: {link}"
        if tag_name == "img":
            img_src = node.get("src")
            if img_src:
                lines.append(f"IMG: {img_src}")
            return current_line, lines  # Continue processing inline

        # If it's a <figure class="table">, save it and SKIP it
        if tag_name == "figure" and "table" in node.get("class", []):
            save_table_as_html(node, icc_code, chapter)

            # Add a placeholder reference for the table in the text output
            lines.append(f"Table: {table_counter}")
            return current_line, lines  # Skip processing this figure further

        if tag_name == "table":
            save_table_as_html(node, icc_code, chapter, is_table=True)
            lines.append(f"T_Table: {table_counter}")
            return current_line, lines  # Skip processing this table further

        if tag_name == "span":
            span_classes = node.get("class", [])  # Get list of classes, or an empty list if None
            if "section_number" in span_classes:
                span_text = node.get_text(strip=True)  # Extract text from the span
                span_text += " !@#"  # Append custom string to section number text
                current_line = maybe_add_space(current_line, span_text)

        # Block-level elements trigger line breaks before and after
        if is_block_element(tag_name):
            if current_line.strip():
                lines.append(current_line.strip())
            current_line = ""

            for child in node.children:
                current_line, lines = extract_text_with_structure(child, icc_code, chapter, current_line, lines)

            if current_line.strip():
                lines.append(current_line.strip())
            current_line = ""
        else:
            # Inline elements continue on the same line
            for child in node.children:
                current_line, lines = extract_text_with_structure(child, icc_code, chapter, current_line, lines)

    return current_line, lines

def extract_visible_text(html: str, icc_code, chapter) -> str:
    """
    Given some HTML, return a text string that (roughly) appears
    as rendered to the user. Block elements => line breaks;
    inline elements => single-line, with spacing.
    """
    soup = BeautifulSoup(html, "html.parser")

    # Remove script and style tags
    for tag in soup(["script", "style"]):
        tag.decompose()

    # Walk the parsed DOM
    current_line, lines = extract_text_with_structure(soup, icc_code, chapter)

    # If there's leftover text in `current_line`, add it as a line
    if current_line.strip():
        lines.append(current_line.strip())

    # **Filter out unwanted lines**
    filtered_lines = [
        line for line in lines
        if not (line.strip().lower().startswith("insights") or line.strip() == "➡" or line.strip().lower() == "es" or line.strip().lower() == "e")
    ]

    # Join lines with newlines
    return "\n".join(filtered_lines)

# change icc_code
icc_code = "IBC_2018_Modified"
file = "IBC_2018_chapter-4.html"

modified_icc_code = "IBC_2018"
table_counter = -1
html_file_name = file
chapter = os.path.splitext(html_file_name)[0]

file_name = f"{scraped_html_directory}/{modified_icc_code}/{html_file_name}"
output_directory = f"{regulation_text_directory}/{icc_code}"
os.makedirs(output_directory, exist_ok=True)

with open(file_name, "r", encoding="utf-8") as f:
    full_html = f.read()

# Parse full HTML
soup = BeautifulSoup(full_html, "html.parser")

# Find the <section> with class="chapter"
target_section = soup.find("section", class_="chapter")

if not target_section:
    print(file_name)
    print("No <section> with class='chapter' found.")
    sys.exit(0)

# Convert just that section to a string (or pass the Tag object directly)
section_html = str(target_section)

# Extract text from that portion
text_output = extract_visible_text(section_html, icc_code, chapter)

txt_file = html_file_name.replace(".html", ".txt")
output_file = f"{output_directory}/{txt_file}"

# Write the extracted text to a file
with open(output_file, "w", encoding="utf-8") as f:
    f.write(text_output)

# print(f"Extracted text saved to: {output_file}")