from pydantic import BaseModel
from typing import Optional, List

class FusionRequest(BaseModel):
    domain: str
    website_text: Optional[str] = ""
    pdf_text: Optional[str] = ""
    job_posts: Optional[List[str]] = []
    news_snippets: Optional[List[str]] = []
