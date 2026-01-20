from config import test_extract
import re
import json

from langchain_community.chat_models import ChatOllama
from langchain.chains import LLMChain
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage
import tiktoken

from langchain_community.chat_models import ChatOllama
from langchain.chains import LLMChain
from langchain_core.prompts import PromptTemplate
from langchain.schema import Document

# Tokenizer function to count tokens
def count_tokens(text: str, model: str = "gpt-3.5-turbo") -> int:
    enc = tiktoken.encoding_for_model(model)
    return len(enc.encode(text))



string = "Anchors must be designed to resist earthquake forces exceeding 20% of the total factored anchor shear force, using Section 17.5 for determining design shear strength. (1905.1.8)        Exceptions:\n            1. For the calculation of the in-plane shear strength of anchor bolts attaching wood sill plates of bearing or nonbearing walls of light-frame wood structures to foundations or foundation stem walls, the in-plane shear strength in accordance with 17.5.2 and 17.5.3 need not be computed and 17.2.3.5.3 shall be deemed to be satisfied provided all of the following are met:\n                1.1. The allowable in-plane shear strength of the anchor is determined in accordance with ANSI/AWC NDS Table 12E for lateral design values parallel to grain.\n                1.2. The maximum anchor nominal diameter is \u215d inch (16 mm).\n                1.3. Anchor bolts are embedded into concrete a minimum of 7 inches (178 mm)"
print(count_tokens(string))
