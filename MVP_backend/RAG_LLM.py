from langchain_openai import ChatOpenAI  # Correct class for chat models
from langchain.schema import HumanMessage, AIMessage, SystemMessage  # Required for chat models
import os
from dotenv import load_dotenv

load_dotenv()

openai_api_key = os.getenv("OPENAI_API_KEY")

# Global chat history to maintain conversation context
chat_history = [
    SystemMessage(content="You are an AI assistant specializing in building code regulations. Answer queries using the provided context.")
]

def query_llm(query_text, ranked_results):
    """
    Query the vectorstore, retrieve relevant context, and send a prompt to the LLM.
    Maintains conversation history.
    """
    global chat_history  # Ensure we're modifying the global chat history

    # Extract content from all results
    context_with_sections = "\n\n".join(
        [f"Section Referenced: {res.metadata.get('section', 'Unknown')}\n{res.page_content}" for res, _ in
         ranked_results]
    )

    # Append user query and context as a new message in chat history
    user_message = HumanMessage(content=f"""
    Query: {query_text}

    Context (with referenced sections):
    {context_with_sections}

    Your task is to answer the query **only using the provided context**. 
    - If the context does not contain sufficient information, say: "I don't know based on the provided information."
    - Clearly indicate which sections you referenced when forming your answer.
    """)

    chat_history.append(user_message)

    # Initialize OpenAI Chat model
    llm = ChatOpenAI(model="gpt-4", api_key=openai_api_key)

    # Get LLM response
    response = llm.invoke(chat_history)

    # Append AI response to chat history to keep the conversation flowing
    chat_history.append(AIMessage(content=response.content))

    return response.content  # Return only the text response

# Example usage:
# user_input = "What are the regulations for fire safety in high-rise buildings?"
# print(query_llm(user_input, ranked_results))
