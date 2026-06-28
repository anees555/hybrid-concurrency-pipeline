import aiohttp
import asyncio


async def download_file(session, url, max_retries=3):
    header_variants = [
        {},
        {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/126.0.0.0 Safari/537.36"
            ),
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
        },
        {
            "User-Agent": (
                "Mozilla/5.0 (X11; Linux x86_64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/126.0.0.0 Safari/537.36"
            ),
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.8",
            "Referer": "https://www.google.com/",
        },
    ]

    last_error = None
    for attempt in range(max_retries):
        headers = header_variants[min(attempt, len(header_variants) - 1)]
        try:
            async with session.get(url, headers=headers) as response:
                response.raise_for_status()
                return await response.text()
        except (aiohttp.ClientResponseError, aiohttp.ClientError, asyncio.TimeoutError) as error:
            last_error = error
            if attempt < max_retries - 1:
                await asyncio.sleep(0.5 * (attempt + 1))

    raise last_error
 