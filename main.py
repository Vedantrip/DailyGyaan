from __future__ import annotations

import asyncio
import xml.etree.ElementTree as ET
from typing import Any
from urllib.parse import quote_plus

import httpx
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pathlib import Path

app = FastAPI(title="DailyGyaan News Dashboard", version="1.0.0")

BASE_DIR = Path(__file__).resolve().parent


@app.get("/", include_in_schema=False)
async def dashboard():
    return FileResponse(BASE_DIR / "index_fixed.html", media_type="text/html")


@app.get("/index_fixed.html", include_in_schema=False)
async def dashboard_file():
    return FileResponse(BASE_DIR / "index_fixed.html", media_type="text/html")


@app.get("/sources.js", include_in_schema=False)
async def source_config():
    return FileResponse(BASE_DIR / "sources.js", media_type="application/javascript")

# Local development only. Restrict this further if you deploy the backend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://127.0.0.1:8000",
        "http://localhost:8000",
        "null",  # Allows local file previews during development; prefer localhost.
    ],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)

BING_RSS_URL = "https://www.bing.com/news/search"
USER_AGENT = "Mozilla/5.0 (compatible; LocalNewsBrief/1.0)"


def text_of(element: ET.Element | None) -> str:
    if element is None:
        return ""
    return "".join(element.itertext()).strip()


def parse_rss(xml_text: str) -> list[dict[str, str]]:
    """Parse RSS while tolerating namespaced source elements used by news aggregators."""
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as exc:
        raise HTTPException(status_code=502, detail=f"News provider returned invalid XML: {exc}")

    if not list(root.findall(".//item")):
        raise HTTPException(status_code=502, detail="News provider returned no RSS items (possibly a block page or an empty feed).")

    items: list[dict[str, str]] = []
    for item in root.findall(".//item"):
        source_el = next(
            (child for child in item if child.tag.rsplit("}", 1)[-1].lower() == "source"),
            None,
        )
        items.append(
            {
                "title": text_of(item.find("title")),
                "link": text_of(item.find("link")),
                "pubDate": text_of(item.find("pubDate")),
                "description": text_of(item.find("description")),
                "sourceTag": text_of(source_el),
                "sourceUrl": source_el.attrib.get("url", "") if source_el is not None else "",
            }
        )
    return items


@app.get("/api/health")
async def health() -> dict[str, str]:
    return {"status": "ok", "service": "Local News RSS Backend"}


@app.get("/api/rss")
async def get_rss(query: str = Query(..., min_length=2, max_length=1000)) -> list[dict[str, str]]:
    """Fetch Bing RSS first, then Google News RSS if Bing is unavailable or empty."""
    timeout = httpx.Timeout(22.0, connect=8.0)
    headers = {"User-Agent": USER_AGENT, "Accept": "application/rss+xml, application/xml, text/xml;q=0.9, */*;q=0.8"}
    google_url = "https://news.google.com/rss/search"
    providers = [
        (BING_RSS_URL, {"q": query, "format": "rss"}),
        (google_url, {"q": query, "hl": "en-IN", "gl": "IN", "ceid": "IN:en"}),
    ]
    errors: list[str] = []

    async with httpx.AsyncClient(timeout=timeout, follow_redirects=True, headers=headers) as client:
        for provider_url, params in providers:
            try:
                response = await client.get(provider_url, params=params)
                response.raise_for_status()
                items = parse_rss(response.text)
                if items:
                    return items
            except (httpx.HTTPError, HTTPException) as exc:
                errors.append(f"{provider_url.split('/')[2]}: {getattr(exc, 'detail', str(exc))}")

    raise HTTPException(
        status_code=502,
        detail="All news feeds failed. " + " | ".join(errors),
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
