from dataclasses import dataclass
from typing import Optional
from urllib.parse import urlparse

import httpx
import trafilatura


@dataclass
class ScrapeResult:
    url: str
    title: Optional[str]
    content: Optional[str]
    success: bool
    error: Optional[str] = None


async def fetch_page(url: str) -> str:
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (compatible; JobOutreachAgent/0.1)"
        )
    }

    timeout = httpx.Timeout(15.0)

    async with httpx.AsyncClient(
        headers=headers,
        timeout=timeout,
        follow_redirects=True,
    ) as client:
        response = await client.get(url)
        response.raise_for_status()

        content_type = response.headers.get("content-type", "")

        if "text/html" not in content_type.lower():
            raise ValueError("URL did not return an HTML page")

        return response.text


def extract_content(html: str) -> tuple[Optional[str], Optional[str]]:
    content = trafilatura.extract(
        html,
        include_comments=False,
        include_tables=True,
        favor_precision=True,
    )

    metadata = trafilatura.extract_metadata(html)

    title = metadata.title if metadata else None

    return title, content


async def scrape_company(url: str) -> ScrapeResult:
    parsed_url = urlparse(url)

    if parsed_url.scheme not in {"http", "https"} or not parsed_url.netloc:
        return ScrapeResult(
            url=url,
            title=None,
            content=None,
            success=False,
            error="Invalid URL",
        )

    try:
        html = await fetch_page(url)
        title, content = extract_content(html)

        if not content:
            return ScrapeResult(
                url=url,
                title=title,
                content=None,
                success=False,
                error="Could not extract readable content",
            )

        return ScrapeResult(
            url=url,
            title=title,
            content=content,
            success=True,
        )

    except httpx.TimeoutException:
        error = "Request timed out"

    except httpx.HTTPStatusError as exc:
        error = f"HTTP error: {exc.response.status_code}"

    except httpx.RequestError as exc:
        error = f"Network error: {str(exc)}"

    except Exception as exc:
        error = f"Scraping error: {str(exc)}"

    return ScrapeResult(
        url=url,
        title=None,
        content=None,
        success=False,
        error=error,
    )
