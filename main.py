import asyncio, multiprocessing, threading
import requests

# async with aiohttp.ClientSession() as session:
    
def read_file(file_path):
    with open(file_path, "r") as f:
        urls = [line.strip() for line in f if line.strip()]
        return urls
# print(read_file("urls.txt"))

def downloadFile(url):
    print(f"Start downloading {url}")
    response = requests.get(url)
    response.raise_for_status()
    return response.text


def save_file(html, filename):
    with open(f"downloads/files{filename}.html", "w", encoding="utf-8") as f:
        f.write(html)
