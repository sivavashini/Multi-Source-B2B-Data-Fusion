from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.schemas.request import FusionRequest

from app.extraction.claim_extractor import extract_claims
from app.fusion.claim_fuser import fuse_claims
from app.synthesis.explanation import build_explanation
from app.synthesis.strict_schema import to_strict_json

app = FastAPI(title="Multi-Source B2B Data Fusion Engine")

@app.post("/fuse")
def fuse_company(request: FusionRequest):
    claims = []
    sources = []

    if request.website_text:
        claims.append(extract_claims(request.website_text, "website"))
        sources.append("Website")

    if request.pdf_text:
        claims.append(extract_claims(request.pdf_text, "pdf"))
        sources.append("PDF")

    for job in request.job_posts:
        claims.append(extract_claims(job, "job_post"))
        sources.append("Job Post")

    for news in request.news_snippets:
        claims.append(extract_claims(news, "news"))
        sources.append("News")

    fields = fuse_claims(claims)
    # Build strict JSON output shape
    result = to_strict_json(fields, sources, request.domain)
    result["profile_explanation"] = build_explanation(result)

    return result

# Serve the frontend UI from / (index.html in frontend/)
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
