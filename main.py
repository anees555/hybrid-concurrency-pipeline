import asyncio, multiprocessing, threading, aiohttp
import requests
from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import ProcessPoolExecutor
from downloader import download_file
from file_manager import read_urls, save_file
from analyzer import analyse_html_file
from report import generate_report
import time


# performing download process using asyncio in order to concurrent start of all download without waiting.

async def download_all_urls(urls):
    time1 = time.perf_counter()
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/126.0.0.0 Safari/537.36"
        )
    }

    async with aiohttp.ClientSession(headers=headers) as session:
        tasks = [download_file(session, url) for url in urls]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        time2 = time.perf_counter()
        print(f"Time take for downloading: {time2 - time1} seconds")
        return results

    

    
def save_all(html_pages):
    time3 = time.perf_counter()
    saved_files = []
    with ThreadPoolExecutor() as executor:
        futures = []
        urls = read_urls("urls.txt")
        for index, (url, html) in enumerate(zip(urls, html_pages), start=1):
            if isinstance(html, Exception):
                print(f"Skipping failed download for {url}: {html}")
                continue
            futures.append(executor.submit(save_file, html, url, index))
        for future in futures:
            saved_files.append(future.result())
    time4 = time.perf_counter()
    print(f"Time take for saving: {time4 - time3} seconds")
    return saved_files

def analyze_all(saved_files):
    with ProcessPoolExecutor() as executor:
        return list(executor.map(analyse_html_file, saved_files))


async def main():
    urls = read_urls("urls.txt")
    html_pages = await download_all_urls(urls)
    saved_files = save_all(html_pages)
    results = analyze_all(saved_files)
    report_path = generate_report(results)
    print(f"Final report available at: {report_path}")


if __name__ == "__main__":
    asyncio.run(main())