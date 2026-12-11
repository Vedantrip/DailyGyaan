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
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as exc:
        raise HTTPException(status_code=502, detail=f"News provider returned invalid XML: {exc}")

    items: list[dict[str, str]] = []
    for item in root.findall(".//item"):
        source_el = item.find("source")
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
    params = {"q": query, "format": "rss"}
    timeout = httpx.Timeout(18.0, connect=8.0)

    # Retry transient provider/network failures a small number of times.
    last_error: Exception | None = None
    for attempt in range(2):
        try:
            async with httpx.AsyncClient(
                timeout=timeout,
                follow_redirects=True,
                headers={"User-Agent": USER_AGENT},
            ) as client:
                response = await client.get(BING_RSS_URL, params=params)
                response.raise_for_status()

                content_type = response.headers.get("content-type", "").lower()
                body = response.text
                if not body.strip():
                    raise HTTPException(status_code=502, detail="News provider returned an empty response.")
                if "html" in content_type and "<rss" not in body.lower():
                    raise HTTPException(
                        status_code=502,
                        detail="News provider returned a web page instead of RSS. Try again later.",
                    )
                return parse_rss(body)

        except HTTPException:
            raise
        except (httpx.TimeoutException, httpx.HTTPError) as exc:
            last_error = exc
            if attempt == 0:
                await asyncio.sleep(1.5)

    raise HTTPException(
        status_code=502,
        detail=f"Could not retrieve Bing News RSS after retry: {last_error}",
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
