from config import test_extract
import re
import json
import tiktoken

from langchain_community.chat_models import ChatOllama
from langchain.chains import LLMChain
from langchain_core.prompts import PromptTemplate
from langchain.schema import Document

# Initialize the ChatOllama model
llm = ChatOllama(model="llama3.1", temperature=0)


# Tokenizer function to count tokens
def count_tokens(text: str, model: str = "gpt-3.5-turbo") -> int:
    enc = tiktoken.encoding_for_model(model)
    return len(enc.encode(text))


# Create the summarization prompt template
prompt = PromptTemplate(
    input_variables=["context"],
    template=(
        "1. You are a construction regulation summarizer, summarizing different sections of the 2018 International Building Code (IBC). Your task is to provide concise summaries while retaining key details. Just give the summary and include the specific section numbers. \n"
        "2. If Exceptions: are mentioned, include that in the summary. \n"
        "3. Ensure that the summaries are not too long—aim for around 50 tokens. This is important. \n\n"
        "{context}\n\n"
        "Summary:"
    )
)

# Create a chain for summarization
chain = LLMChain(llm=llm, prompt=prompt)

TOKEN_LIMIT = 250
TOKEN_THRESHOLD = 50

def summarize_text(text: str) -> str:
    # Check token count
    num_tokens = count_tokens(text)

    if num_tokens < TOKEN_THRESHOLD:
        # print("\nText is under 100 tokens. Returning original text.")
        return text.strip()

    # Convert the input text into a Document object
    doc = Document(page_content=text)

    # Invoke the LLM with the document content
    result = chain.invoke({"context": doc.page_content})

    # Print the summary
    # print("\nSummary:")
    if isinstance(result, dict) and "text" in result:
        # print("CONTEXT")
        # print(result["context"].strip())
        # print("TEXT")
        # print(result["text"].strip())
        return result["text"].strip()
    elif isinstance(result, str):  # If the model returns a raw string
        print(result.strip())
        return result.strip()
    elif hasattr(result, "content"):  # If it's an AIMessage object
        print(result.content.strip())
        return result.content.strip()


def parse_text(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()

    chunks = []
    current_section = None
    section_dict = {}

    for line in lines:
        line = line.rstrip()
        if '!@#' in line:
            parts = line.split('!@#')
            section_part = parts[0].strip()

            if 'SECTION' in section_part:
                section_number = parts[1].strip()
                section_dict[section_number] = section_part.replace('SECTION', '').strip()
                continue

            match = re.match(r'(?P<section>\d+(?:\.\d+)*) !@# (?P<title>.+)', line)
            if match:
                section_number, section_title = match.group("section"), match.group("title").strip()

                # Store section title in dictionary
                section_dict[section_number] = section_title

                # Store previous section chunk
                if current_section:
                    chunks.append(current_section)

                # Start new chunk
                current_section = {
                    "section": section_number,
                    "title": section_title,
                    "content": section_title + ": ",  # Append title at the beginning
                    "metadata": []  # Metadata will be added later
                }
        else:
            if current_section:
                current_section["content"] += line + "\n"

    # Append last chunk
    if current_section:
        chunks.append(current_section)

    # Assign metadata to each chunk
    for chunk in chunks:
        section_parts = chunk["section"].split('.')
        parent_sections = ['.'.join(section_parts[:i]) for i in range(1, len(section_parts))]
        chunk["metadata"] = [f"{sec}" for sec in parent_sections if sec in section_dict]

    return section_dict, chunks


def merge_chunks(chunks):
    merged_chunks = []
    tokenizer = tiktoken.get_encoding("cl100k_base")  # Using OpenAI tokenizer

    i = 0
    while i < len(chunks):
        current_chunk = chunks[i]
        current_tokens = len(tokenizer.encode(current_chunk["content"]))
        merged_sections = [current_chunk["section"]]  # Track merged sections

        while (i + 1) < len(chunks):
            next_chunk = chunks[i + 1]
            next_tokens = len(tokenizer.encode(next_chunk["content"]))
            total_tokens = current_tokens + next_tokens

            # Check if merging conditions are met
            if total_tokens > TOKEN_LIMIT:
                break

            first_parent_current = current_chunk["metadata"][-1] if current_chunk["metadata"] else None
            first_parent_next = next_chunk["metadata"][-1] if next_chunk["metadata"] else None

            if first_parent_current != first_parent_next and not next_chunk["section"].startswith(
                    current_chunk["section"]):
                break

            # Merge content
            current_chunk["content"] += "\n" + next_chunk["content"]
            merged_sections.append(next_chunk["section"])
            current_tokens = total_tokens

            # Keep metadata of the parent chunk
            if next_chunk["section"].startswith(current_chunk["section"]):
                current_chunk["metadata"] = current_chunk["metadata"]

            i += 1  # Move to next chunk

        current_chunk["merged_sections"] = merged_sections  # Store merged sections in the chunk
        current_chunk["token_count"] = current_tokens  # Store token count
        merged_chunks.append(current_chunk)
        i += 1

    return merged_chunks


def split_large_chunks(chunks):
    tokenizer = tiktoken.get_encoding("cl100k_base")
    split_chunks = []

    for chunk in chunks:
        token_count = len(tokenizer.encode(chunk["content"]))

        if token_count > TOKEN_LIMIT:
            parts = chunk["content"].split("\n")  # Split content by lines

            new_chunks = []
            current_chunk = ""
            current_tokens = 0
            part_num = 1
            parent_list = []

            for line in parts:
                line_tokens = len(tokenizer.encode(line))
                leading_spaces = len(line) - len(line.lstrip())

                # Maintain parent list based on indentation
                while parent_list and (len(parent_list[-1]) - len(parent_list[-1].lstrip())) >= leading_spaces:
                    parent_list.pop()

                if current_tokens + line_tokens > TOKEN_LIMIT and current_chunk:
                    parent_context = "\n".join(parent_list) + "\n"
                    new_chunks.append({
                        "section": chunk["section"],
                        "title": chunk["title"],
                        "content": current_chunk.strip(),
                        "metadata": chunk["metadata"],
                        "part": part_num
                    })
                    current_chunk = summarize_text(parent_context)
                    current_tokens = len(tokenizer.encode(current_chunk))
                    part_num += 1

                parent_list.append(line)
                current_chunk += line + "\n"
                current_tokens += line_tokens

            if current_chunk:
                new_chunks.append({
                    "section": chunk["section"],
                    "title": chunk["title"],
                    "content": current_chunk.strip(),
                    "metadata": chunk["metadata"],
                    "part": part_num
                })

            split_chunks.extend(new_chunks)
        else:
            split_chunks.append(chunk)

    return split_chunks

def print_large_chunks(chunks):
    large_chunks = [chunk for chunk in chunks if chunk.get("token_count", 0) > TOKEN_LIMIT]
    print(json.dumps(large_chunks, indent=4))


def process_chunks(split_chunks, section_dict, chunk_dict):
    modified_chunks = []  # Store final modified chunks

    for chunk in split_chunks:
        # if "part" in chunk:
        #     modified_chunks.append(chunk)  # Keep chunk unchanged
        #     continue  # Skip processing for chunks with "part"

        section = chunk.get("section", "N/A")
        title = chunk.get("title", "N/A")
        metadata_string = ""

        for meta in chunk.get("metadata", []):
            if meta in section_dict and meta not in chunk_dict:
                metadata_string += section_dict[meta] + ", "
            elif meta in chunk_dict:
                metadata_string += chunk_dict[meta] + ", "

        if metadata_string:
            metadata_string = metadata_string.strip()
            metadata_token_count = count_tokens(metadata_string)

            if metadata_token_count > 100:
                metadata_summary = summarize_text_merge_metadata(metadata_string)
            else:
                metadata_summary = metadata_string

            # Prepend metadata summary to content
            chunk["content"] = metadata_summary + "\n\n" + chunk["content"]

        # Update token count
        chunk["token_count"] = count_tokens(chunk["content"])

        # Append modified chunk to final list
        modified_chunks.append(chunk)

    return modified_chunks  # Return the modified chunks


prompt_merge_metadata = PromptTemplate(
    input_variables=["context"],
    template=(
        "1. You are a construction regulation summarizer, summarizing different sections of the 2018 International Building Code (IBC). Your task is to provide concise summaries while retaining key details. Just give the summary. Make sure to include the specific section numbers (this is important). \n"
        "2. Ensure that the summaries are not too long—aim for around 50 tokens. This is important. \n\n"
        "{context}\n\n"
        "Summary:"
    )
)

chain_merge = LLMChain(llm=llm, prompt=prompt_merge_metadata)


def summarize_text_merge_metadata(text: str) -> str:
    # Check token count
    num_tokens = count_tokens(text)

    # Convert the input text into a Document object
    doc = Document(page_content=text)

    # Invoke the LLM with the document content
    result = chain_merge.invoke({"context": doc.page_content})

    # Print the summary
    # print("\nSummary:")
    if isinstance(result, dict) and "text" in result:
        # print("CONTEXT")
        # print(result["context"].strip())
        # print("TEXT")
        # print(result["text"].strip())
        return result["text"].strip()
    elif isinstance(result, str):  # If the model returns a raw string
        print(result.strip())
        return result.strip()
    elif hasattr(result, "content"):  # If it's an AIMessage object
        print(result.content.strip())
        return result.content.strip()


def format_chunks(final_chunks):
    modified_chunks = []

    for chunk in final_chunks:
        # Remove "section" and "token_count"
        chunk.pop("section", None)
        chunk.pop("token_count", None)

        # Rename "merged_sections" to "sections"
        chunk["sections"] = chunk.pop("merged_sections", [])

        # Replace values in "sections" and "metadata" using section_dict
        chunk["sections"] = [value for value in chunk["sections"]]
        if "metadata" in chunk:
            chunk["metadata"] = [value for value in chunk["metadata"]]

        # If "part" exists, move "title" into "sections" array
        if "part" in chunk:
            if "title" in chunk:
                chunk["sections"].append(chunk.pop("title"))

        # Otherwise, just remove "title"
        else:
            chunk.pop("title", None)

        modified_chunks.append(chunk)

    return modified_chunks


def write_json_to_file(json_data, file_path):
    """
    Writes a list of JSON objects to a file.

    :param json_data: List of JSON objects (dictionaries)
    :param file_path: Path to the file where JSON data will be stored
    """
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(json_data, file, indent=4)


def read_json_from_file(file_path):
    """
    Reads JSON objects from a file.

    :param file_path: Path to the file containing JSON data
    :return: List of JSON objects (dictionaries)
    """
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def run_setup():
    # Example usage
    file_path = f"{test_extract}/IBC_2018_chapter-19.txt"
    parsed_file = parse_text(file_path)
    section_dict = parsed_file[0]
    chunks = parsed_file[1]
    chunk_dict = {chunk["section"]: chunk["content"].strip() for chunk in chunks}

    merged_chunks = merge_chunks(chunks)
    split_chunks = split_large_chunks(merged_chunks)
    # print(json.dumps(split_chunks, indent=4))
    final_chunks = process_chunks(split_chunks, section_dict, chunk_dict)
    # print(json.dumps(final_chunks, indent=4))
    formatted_chunks = format_chunks(final_chunks)
    print(json.dumps(formatted_chunks, indent=4))
    write_json_to_file(formatted_chunks, "./chunks.json")


# run_setup()




# def query(vectorstore, query_text):
#     # Extract section numbers from the query
#     section_numbers = extract_section_number(query_text)
#
#     # Ensure section_numbers is a list (handle "no" case)
#     if section_numbers == "no":
#         section_numbers = []  # No section numbers found
#     else:
#         section_numbers = section_numbers.split(", ")  # Convert to list
#
#     # Perform semantic similarity search
#     results = vectorstore.similarity_search_with_score(query_text, k=10)  # Retrieve more results
#
#     # Separate results into exact matches and semantic matches
#     exact_match = []
#     semantic_matches = []
#
#     for res, score in results:
#         # Get stored section numbers from metadata
#         stored_sections = res.metadata.get("sections", "").split(", ")
#
#         # # Match parent sections (e.g., "1903.2" should match "1903")
#         # if any(section.startswith(stored) or stored.startswith(section) for stored in stored_sections for section in
#         #        section_numbers):
#         #     exact_match.append((res, score))
#         # else:
#         #     semantic_matches.append((res, score))
#         semantic_matches.append((res, score))
#
#     # Prioritize exact matches first, followed by best-ranked semantic matches
#     ranked_results = sorted(semantic_matches, key=lambda x: x[1], reverse=True)
#
#     # Print results
#     for res, score in ranked_results:
#         print(f"Score: {score}")
#         # print(res.page_content)
#         print("Metadata:", res.metadata)
#         print("-" * 80)




# json_chunks = read_json_from_file("./chunks.json")
# for doc in json_chunks:
#     print(count_tokens(doc["content"]))