import os
import re
from urllib.parse import urlparse

def read_urls(file_path):
    with open(file_path, "r") as f:
        urls = [line.strip() for line in f if line.strip()]
        return urls
    
def _build_file_name(url, index):
    parsed_url = urlparse(url)
    raw_name = f"{parsed_url.netloc}{parsed_url.path}"
    if parsed_url.query:
        raw_name = f"{raw_name}_{parsed_url.query}"
    sanitized_name = re.sub(r"[^a-zA-Z0-9]+", "_", raw_name).strip("_")
    if not sanitized_name:
        sanitized_name = f"page_{index}"
    return f"{sanitized_name}.html"


def save_file(html, url, file_name):
    os.makedirs("downloads", exist_ok=True)
    file_path = os.path.join("downloads", _build_file_name(url, file_name))
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(html)
    return file_path
