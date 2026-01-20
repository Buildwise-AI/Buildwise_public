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
    """Return True if tag_name is typically treated as a block-level element in HTML."""
    return tag_name.lower() in BLOCK_ELEMENTS

def maybe_add_space(current_line: str, new_text: str) -> str:
    """
    Append new_text to current_line, ensuring a single space if needed.

    1. Collapse multiple internal whitespaces in new_text to one space.
    2. Trim leading and trailing spaces in new_text.
    3. If current_line is not empty and does NOT end with a space,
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


def extract_text_with_structure(
    node, icc_code, chapter, current_line="", lines=None, indent_level=0
):
    """
    Recursively traverse the DOM, extracting text while preserving structure.

    RULES:
    1) If we encounter "Exception:" or "Exceptions:", set `in_exception_block = True`.
    2) <li> elements:
       - If `in_exception_block`, indent level += 2.
       - Otherwise, indent level += 1.
    3) Nested <li> elements (e.g. "1.1", "1.2") get an **extra indent level**.
    4) Reset `in_exception_block = False` when a block-level element ends.
    """
    if lines is None:
        lines = []

    in_exception_block = False  # Track state **inside** the function

    def append_line(lines_list, text, base_indent):
        nonlocal in_exception_block
        stripped = text.strip()
        if not stripped:
            return  # Don't append empty lines

        # Remove leading spaces/newlines before checking .startswith
        normalized = stripped.lstrip()

        if normalized.startswith("Exception:") or normalized.startswith("Exceptions:"):
            base_indent += 1
            in_exception_block = True

        lines_list.append(("    " * base_indent) + stripped)

    if isinstance(node, NavigableString):
        current_line = maybe_add_space(current_line, str(node))
        return current_line, lines

    if isinstance(node, Tag):
        tag_name = node.name.lower()

        # --------------------------
        # Skip script and style
        # --------------------------
        if tag_name in ["script", "style"]:
            return current_line, lines

        # --------------------------
        # <br> => line break
        # --------------------------
        if tag_name == "br":
            if current_line.strip():
                append_line(lines, current_line, indent_level)
            return "", lines

        # --------------------------
        # <img>
        # --------------------------
        if tag_name == "img":
            img_src = node.get("src")
            if img_src:
                append_line(lines, f"IMG: {img_src}", indent_level)
            return current_line, lines

        # --------------------------
        # <figure class="table"> or <table>
        # --------------------------
        if tag_name == "figure" and "table" in node.get("class", []):
            save_table_as_html(node, icc_code, chapter)
            append_line(lines, f"Table: {table_counter}", indent_level)
            return current_line, lines
        if tag_name == "table":
            save_table_as_html(node, icc_code, chapter, is_table=True)
            append_line(lines, f"T_Table: {table_counter}", indent_level)
            return current_line, lines

        # --------------------------
        # <span class="section_number">
        # --------------------------
        if tag_name == "span":
            span_classes = node.get("class", [])
            if "section_number" in span_classes:
                span_text = node.get_text(strip=True) + " !@#"
                current_line = maybe_add_space(current_line, span_text)

        # --------------------------
        # <li> => indent children
        # --------------------------
        if tag_name == "li":
            if current_line.strip():
                append_line(lines, current_line, indent_level)
            current_line = ""

            # Detect if the current <li> has a "1.", "2." type label
            label_tag = node.find("span", class_="label")
            label_text = label_tag.get_text(strip=True) if label_tag else ""

            # If we're in an exception block, **increase indent by 2** (instead of 1)
            if in_exception_block:
                child_indent = indent_level + 2
            else:
                child_indent = indent_level + 1

            # If this <li> contains a nested list (e.g. "1.1", "1.2"), **indent by 1 more**
            if re.match(r"^\d+\.\d+$", label_text):
                child_indent += 1

            # Process child nodes of <li>
            for child in node.children:
                current_line, lines = extract_text_with_structure(
                    child, icc_code, chapter, current_line, lines,
                    indent_level=child_indent
                )

            if current_line.strip():
                append_line(lines, current_line, indent_level)

            current_line = ""
            return current_line, lines

        # --------------------------
        # Other block-level => line break, same indent_level
        # but the exception block ends when we exit this block
        # --------------------------
        if is_block_element(tag_name):
            if current_line.strip():
                append_line(lines, current_line, indent_level)
            current_line = ""

            # Process children within the same in_exception_block, but
            # once we finish this block, we end the exception block
            for child in node.children:
                current_line, lines = extract_text_with_structure(
                    child, icc_code, chapter, current_line, lines,
                    indent_level=indent_level
                )

            if current_line.strip():
                append_line(lines, current_line, indent_level)
            current_line = ""

            # Now that the block-level element is finished, exit the exception block
            in_exception_block = False

        else:
            # inline => accumulate text in current_line
            for child in node.children:
                current_line, lines = extract_text_with_structure(
                    child, icc_code, chapter, current_line, lines,
                    indent_level=indent_level
                )

    return current_line, lines



def extract_visible_text(html: str, icc_code, chapter) -> str:
    """
    Given some HTML, return a text string that (roughly) appears
    as rendered to the user, adding indentation for nested block-levels.
    """
    soup = BeautifulSoup(html, "html.parser")

    # Remove script and style tags
    for tag in soup(["script", "style"]):
        tag.decompose()

    current_line, lines = extract_text_with_structure(soup, icc_code, chapter, indent_level=0)

    # If there's leftover text
    if current_line.strip():
        lines.append(current_line.strip())

    # Filter out unwanted lines (same as before)
    filtered_lines = [
        line for line in lines
        if not (
            line.strip().lower().startswith("insights")
            or line.strip() == "➡"
            or line.strip().lower() == "es"
            or line.strip().lower() == "e"
        )
    ]

    return "\n".join(filtered_lines)

# ----------------------------
# Usage example (unchanged):
# ----------------------------

icc_code = "IBC_TEST_Modified"
file = "IBC_2018_chapter-19.html"

modified_icc_code = "IBC_2018"
table_counter = -1
html_file_name = file
chapter = os.path.splitext(html_file_name)[0]

file_name = f"{scraped_html_directory}/{modified_icc_code}/{html_file_name}"
output_directory = f"{regulation_text_directory}/{icc_code}"
os.makedirs(output_directory, exist_ok=True)

with open(file_name, "r", encoding="utf-8") as f:
    full_html = f.read()

soup = BeautifulSoup(full_html, "html.parser")
target_section = soup.find("section", class_="chapter")

if not target_section:
    print(file_name)
    print("No <section> with class='chapter' found.")
    sys.exit(0)

section_html = str(target_section)
text_output = extract_visible_text(section_html, icc_code, chapter)

txt_file = html_file_name.replace(".html", ".txt")
output_file = f"{output_directory}/{txt_file}"

with open(output_file, "w", encoding="utf-8") as f:
    f.write(text_output)
