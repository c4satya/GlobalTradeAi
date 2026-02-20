import re
import os
import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

SERPAPI_KEY = os.getenv("SERPAPI_KEY")

app = FastAPI(title="HS Code Finder API")


class HSRequest(BaseModel):
    product_description: str


def extract_hs_code(text: str):
    """
    Extract 4–8 digit HS codes from text.
    Example formats:
    8471.30
    847130
    HS Code: 090240
    """
    pattern = r"\b\d{4}\.?\d{2,4}\b"
    matches = re.findall(pattern, text)
    return matches


async def search_hs_code(product_description: str):
    query = f"{product_description} HS code"

    url = "https://serpapi.com/search.json"

    params = {
        "q": query,
        "api_key": SERPAPI_KEY,
        "engine": "google"
    }

    async with httpx.AsyncClient() as client:
        response = await client.get(url, params=params)

    if response.status_code != 200:
        raise HTTPException(status_code=500, detail="Search API failed")

    data = response.json()

    extracted_codes = []

    # Search organic results snippets
    if "organic_results" in data:
        for result in data["organic_results"]:
            snippet = result.get("snippet", "")
            title = result.get("title", "")

            codes = extract_hs_code(snippet + " " + title)
            extracted_codes.extend(codes)

    return list(set(extracted_codes))


@app.post("/find-hs-code")
async def find_hs_code(payload: HSRequest):

    if not payload.product_description:
        raise HTTPException(status_code=400, detail="Product description required")

    codes = await search_hs_code(payload.product_description)

    if not codes:
        return {
            "product": payload.product_description,
            "hs_code": None,
            "confidence": "Low",
            "message": "No HS code confidently found"
        }

    return {
        "product": payload.product_description,
        "possible_hs_codes": codes[:5],
        "confidence": "Medium (web extracted)"
    }
