import re
import json
from chromadb import PersistentClient  # ChromaDB client
from langchain_community.vectorstores import Chroma
from langchain.schema import Document
from langchain_openai import OpenAIEmbeddings
import os
from dotenv import load_dotenv
from RAG_LLM import query_llm
import uuid
import datetime

load_dotenv()

openai_api_key = os.getenv("OPENAI_API_KEY")

def read_json_from_file(file_path):
    """Reads JSON objects from a file."""
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)

# Initialize ChromaDB Persistent Client
CHROMA_PATH = "../chroma_db"  # Directory where Chroma will persist data
client = PersistentClient(path=CHROMA_PATH)

def setup_vector_store():
    chunks_read = read_json_from_file("../chunks.json")

    # Convert Chunks into LangChain Document Objects
    docs = [
        Document(
            page_content=f"{chunk['content']}",
            metadata={
                "sections": ", ".join(chunk["sections"]),
                "metadata": ", ".join(chunk["metadata"])
            }
        )
        for chunk in chunks_read
    ]

    # Initialize OpenAI Embeddings
    openai_emb = OpenAIEmbeddings(model="text-embedding-ada-002")  # OpenAI's best embedding model
    # ollama_emb = OllamaEmbeddings(model="mxbai-embed-large")

    # Ensure Collection Uses Cosine Similarity
    collection_name = "regulations"

    # Load existing collection if available, otherwise create a new one
    try:
        collection = client.get_collection(collection_name)
        print(f"Loaded existing Chroma collection: {collection_name}")
    except:
        print("Creating new Chroma collection...")
        collection = client.create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )

    # Store the Chunks into Chroma if the collection is empty
    vectorstore = Chroma(
        collection_name=collection_name,
        persist_directory=CHROMA_PATH,
        embedding_function=openai_emb,
    )

    # Check if documents already exist to avoid duplicates
    if vectorstore._collection.count() == 0:
        print("Adding new documents to ChromaDB...")
        vectorstore.add_documents(docs)
        vectorstore.persist()  # Save to disk
    else:
        print(f"ChromaDB already contains {vectorstore._collection.count()} documents. Skipping insertion.")

    return vectorstore

# Regex for extracting section numbers
SECTION_PATTERN = r'\b\d{3,4}(?:\.\d+)*\b'  # Allows multiple dots

def extract_section_number(sentence_text):
    """Extracts section numbers using regex."""
    extracted_sections = re.findall(SECTION_PATTERN, sentence_text)
    return extracted_sections

def query_method(vectorstore, query_text):
    """Perform a semantic similarity search in ChromaDB and include sections from metadata."""

    # Extract section numbers from the user query
    section_numbers = extract_section_number(query_text)
    print(f"Extracted Sections: {section_numbers}")

    # Perform a semantic similarity search (lower scores = better match in ChromaDB)
    results = vectorstore.similarity_search_with_score(query_text, k=5)

    # Retrieve all stored documents and their metadata
    stored_data = vectorstore._collection.get(include=["documents", "metadatas"])

    section_based_results = []
    for section in section_numbers:
        for doc, meta in zip(stored_data["documents"], stored_data["metadatas"]):
            # print(f"\nChecking Document Metadata: {meta}")  # ✅ Print metadata for debugging

            # Ensure "sections" is a list (convert if stored as a string)
            sections_list = meta.get("sections", [])
            if isinstance(sections_list, str):
                sections_list = sections_list.split(", ")  # Convert string to list

            # Ensure "metadata" is also treated as a list
            metadata_list = meta.get("metadata", [])
            if isinstance(metadata_list, str):
                metadata_list = metadata_list.split(", ")  # Convert string to list

            # Determine match and assign score
            if section in sections_list:
                score = 0.0  # ✅ Found in "sections", assign lowest score
                # print(f"✅ Match found for section {section} in SECTIONS! (Score: {score})")
            # elif section in metadata_list:
            #     score = 0.1  # ✅ Found in "metadata", slightly higher score
            #     # print(f"✅ Match found for section {section} in METADATA! (Score: {score})")
            else:
                continue  # Skip if no match

            # Append to results with the determined score
            section_based_results.append((Document(page_content=doc, metadata=meta), score))

    # Combine semantic and section-based matches
    all_results = results + section_based_results

    # Remove duplicates (avoid showing the same chunk twice)
    unique_results = {}
    for res, score in all_results:
        unique_results[res.page_content] = (res, score)

    # Sort results by score (ascending order: lower is better)
    ranked_results = sorted(unique_results.values(), key=lambda x: x[1])  # Smallest scores first

    # Display results
    return ranked_results
    # for res, score in ranked_results:
    #     print(f"Score: {score}")  # Lower is better
    #     # print(f"Content: {res.page_content[:500]}...")  # Print first 500 chars for readability
    #     print("Metadata:", res.metadata)
    #     print("-" * 80)

# def generate_session_id():
#     """Generate a unique session ID."""
#     return str(uuid.uuid4())  # Generates a random UUID
#
# # Set up ChromaDB vector store
# vec = setup_vector_store()
# print("Collection metadata:", vec._collection._client.get_collection("regulations").metadata)
# current_session_id = generate_session_id()
#
# # Generate session ID and create a log file
# log_file_path = f"{current_session_id}.txt"
#
# # Get the current date and time
# current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#
# # Create the log file and write session details
# with open(log_file_path, "w", encoding="utf-8") as log_file:
#     log_file.write(f"Session ID: {current_session_id}\n")
#     log_file.write(f"Date & Time: {current_time}\n")  # Logs the date and time at the start
#     log_file.write("=" * 80 + "\n")  # Divider
#
# # Query Loop
# while True:
#     user_query = input("Enter your query (or type 'quit' to exit): ").strip()
#     if user_query.lower() == "quit":
#         print("Exiting query system.")
#         break
#
#     ranked_results = query(vec, user_query)
#     response = query_llm(user_query, ranked_results)
#
#     # Log the conversation to the session file
#     with open(log_file_path, "a", encoding="utf-8") as log_file:
#         log_file.write("─" * 80 + "\n")  # Section divider
#         log_file.write(f"User Query: {user_query}\n")
#         log_file.write(f"Response: {response}\n")
#         log_file.write("─" * 80 + "\n\n")  # Section divider
#
#     print(response)


# vec.delete_collection()
# temp_query = "1901 GENERAL,\n\n1901.4 Composite structural steel and concrete structures.: Systems of structural steel acting compositely with reinforced concrete shall be designed in accordance with Section 2206 of this code.\n"
# query(vec, temp_query)


# def query(vectorstore, query_text, section_numbers):
#     """Perform a semantic similarity search in ChromaDB."""
#     results = vectorstore.similarity_search_with_score(query_text, k=5)  # Retrieve more results
#
#     ranked_results = sorted(results, key=lambda x: x[1], reverse=True)  # Sort by relevance
#
#     for res, score in ranked_results:
#         print(f"Score: {score}")
#         print("Metadata:", res.metadata)
#         print("Result: ", res)
#         print("-" * 80)
