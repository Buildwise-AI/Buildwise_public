from langchain_community.chat_models import ChatOllama
from langchain.chains import LLMChain
from langchain_core.prompts import PromptTemplate
from langchain.schema import Document

# Initialize the LLM model with Llama 3.1 via Ollama
llm = ChatOllama(model="llama3.1", temperature=0)

# Define a more structured summarization prompt
prompt = PromptTemplate(
    input_variables=["context"],
    template=(
        "You are an AI assistant tasked with summarizing text.\n"
        "Please provide a concise summary of the following text:\n\n"
        "{context}\n\n"
        "Summary:"
    )
)

# Create a chain with the prompt and LLM
chain = LLMChain(llm=llm, prompt=prompt)

# Input text to process
text = "Tesla welcome to India. India’s 1st showroom at Mumbai's BKC, establishing its 1st showroom in India spanning 4000 sq ft. This is a significant milestone for Tesla in India. The Indian market has the potential to greatly influence the electric vehicle sector across the country. It will be interesting to see the competition in the EV segment in India and Tesla's pricing. This is just the beginning of the EV revolution in India. Go Bharat!"

# Convert the input text into a Document object
doc = Document(page_content=text)

# Invoke the LLM with the document content
result = chain.invoke({"context": doc.page_content})

# Print the summary
print("\nSummary:")
if isinstance(result, dict) and "text" in result:
    print(result["text"].strip())
elif isinstance(result, str):  # If the model returns a raw string
    print(result.strip())
elif hasattr(result, "content"):  # If it's an AIMessage object
    print(result.content.strip())
