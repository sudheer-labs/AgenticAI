from pydantic import BaseModel, Field
from typing import List
import re

class DocumentCutoff(BaseModel):
    last_valid_headline: str = Field(description="The exact text of the very last actual news headline before menus, footers, or navigation links begin.")

def get_dynamic_cutoff_anchor(llm_client, raw_markdown: str) -> str:
    # Extract ONLY the lines that start with a header to save tokens
    headers_only = "\n".join([line for line in raw_markdown.split("\n") if line.strip().startswith("###")])
    

    # Ask a low-cost model to identify the true boundary line
    completion = llm_client.beta.chat.completions.parse(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system", 
                "content": "You are a structural document analyzer. Look at this list of markdown headings from a crawled tech website. Identify the very last heading that represents an actual, substantive news article content before the boilerplate footer, social links, or navigation menus begin."
            },
            {"role": "user", "content": headers_only}
        ],
        response_format=DocumentCutoff,
    )
    
    return completion.choices[0].message.parsed.last_valid_headline

def dynamic_agentic_chunker(llm_client, raw_markdown: str) -> List[str]:
    # Phase 1: Dynamically find the boundary headline
    boundary_headline = get_dynamic_cutoff_anchor(llm_client, raw_markdown)
    
    # Phase 2: Slice the markdown right after that article's content ends
    sections = re.split(r"(?=### )", raw_markdown)
    clean_article = []
    
    for section in sections:
        if not section.strip():
            continue
        
        clean_article.append(section)
        
        # Once we append the section that matches our dynamic boundary, we stop!
        if boundary_headline in section:
            break
            
    return clean_article