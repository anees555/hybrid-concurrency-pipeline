import asyncio
import aiohttp


async def download_file(session, url):
        async with session.get(url) as response:
            response.raise_for_status()
            html = await response.text()
            return html
 