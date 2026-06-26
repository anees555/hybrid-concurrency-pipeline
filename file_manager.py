import os

def read_urls(file_path):
    with open(file_path, "r") as f:
        urls = [line.strip() for line in f if line.strip()]
        return urls
    
def save_file(html, file_name):
    os.makedirs("downloads", exist_ok=True)
    with open(f"downloads/file{file_name}.html", "w", encoding="utf-8") as f:
        f.write(html)
