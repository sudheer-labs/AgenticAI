import os, json
import re
from dotenv import load_dotenv
from typing import TypedDict, List, Annotated, Literal

from pydantic import BaseModel, Field

from langchain_core.messages import ChatMessage, HumanMessage, SystemMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_text_splitters import MarkdownHeaderTextSplitter
from langchain_core.tools import tool
from langgraph.graph import StateGraph, START, END
from openai import OpenAI
from tavily import TavilyClient
import trafilatura

from chunker import dynamic_agentic_chunker


SYSTEM_PROMPT = f"""You are a helpful Research assistant.
    You have access to the following tools:
    1. search(query: str) -> str: Use this tool to search the web for information

    IMPORTANT:
    - Don't rewrite the user query. Use it as input to the tools when needed.
    - The tool input should be the original user query or a part of it, not a rewritten version.

    When you want to use a tool, respond with a JSON object in the following format:
    TOOL = {{
        "tool": "tool_name",
        "input": "tool_input"
    }}

    Example: If a user query is "What is the latest news on Kubernetes?", you might respond with:
    TOOL = {{
        "tool": "search",
        "input": "What is the latest news on Kubernetes?"
    }}
    When you don't need to use a tool, respond normally.
    """

def search(query: str, tavily_client: TavilyClient) -> str:
    
    print(f"Searching for '{query}'")
    tavily_response = tavily_client.search(
        query=query,
        num_results=5,
        include_raw_content=True
    )
    # print(f"Tavily Search Results: {json.dumps(tavily_response, indent =4)}") # {url, title content , score, raw_content(null)}
    
    # Retrieving the url of the top search result
    raw_content = tavily_response["results"][0]["raw_content"]
    # print(f"Raw Content - {json.dumps(raw_content, indent=4)}")
    
    if raw_content:
        # Remove markdown images
        text = re.sub(r'!\[.*?\]\(.*?\)', '', raw_content)

        # Remove empty image tags
        text = re.sub(r'!\[\]\(.*?\)', '', text)

        # Remove bold markers
        text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)

        # Remove excessive blank lines
        text = re.sub(r'\n{3,}', '\n\n', text)

        # with open("output.md", "w", encoding="utf-8") as f:
        #     f.write(text)

        return text.strip()
    else:
        return "No content found"


def llm_call(llm_client, SYSTEM_PROMPT, user_query, tavily_client) -> str:
    
    # llm = ChatOpenAI(
    #     model="gpt-4o-mini",
    #     temperature=0,
    #     api_key=openai_key
    # )

    response = llm_client.responses.create(
    model="gpt-4o-mini",
    input=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_query }
    ]
    )
    # print(response.output_text)
    if response.output_text.startswith("TOOL ="):
        tool_response = json.loads(response.output_text[len("TOOL ="):].strip())
        if tool_response["tool"] == "search":
            search_result = search(tool_response["input"],tavily_client)
            # print(f"Tool Output: {search_result}")
    else:
        print("TOOL call not found in the response, responding back with the original output.")
        return response.output_text

    return search_result
    


if __name__ == "__main__":

    load_dotenv()
    OPENAI_KEY = os.getenv("OPENAI_API_KEY")
    llm_client = OpenAI(api_key=OPENAI_KEY)
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
    tavily_client = TavilyClient(api_key=TAVILY_API_KEY)

    user_query = "What is the latest news on Intelligent Agents?"
    
    text = llm_call(llm_client, SYSTEM_PROMPT, user_query, tavily_client)
    chunks = dynamic_agentic_chunker(llm_client, text)

    all_chunks = " ".join(chunk for chunk in chunks)
    user_query = f"Summarize the following news content in 2-3 sentences:\n\n{all_chunks}"

    text = llm_call(llm_client, SYSTEM_PROMPT, user_query, tavily_client)

    print("""\n\nFinal Summary:\n\n""")

    print(text)

    

# def retrieve_chunks(text, chunk_size=250, chunk_overlap=0.10):
    
#     headers_to_split_on = [
#                     ("#", "header1"),
#                     ("##", "header2"),
#                     ("###", "header3"),
#                 ]
#     markdown_splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_split_on,
#                                                strip_headers=False)

#     header_chunks = markdown_splitter.split_text(text)
#     text_splitter = RecursiveCharacterTextSplitter(
#         chunk_size = chunk_size, 
#         chunk_overlap=chunk_overlap,
#         length_function=len,
#         is_separator_regex=False,
#         separators=[
#             "\n\n",   # Paragraphs
#             "\n",     # Lines
#             " ",      # Words
#             ""]       # Characters
#     )
#     final_chunks = []
    
#     text_chunks = text_splitter.split_text(text)
#     for id, chunk in enumerate(text_chunks):
#         final_chunks.append({
#             "id": id+1,
#             "content": chunk
#         })
#     return final_chunks