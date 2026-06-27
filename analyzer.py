from bs4 import BeautifulSoup
import os
from collections import Counter
import re

def analyse_html_file(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        html = file.read()
        soup = BeautifulSoup(html, "html.parser")
        text = soup.get_text()
        #count words
        words = len(text.split())

        # count links
        links = len(soup.find_all("a"))

        #  count images
        images = len(soup.find_all("img"))

        # count headings
        headings = sum(len(soup.find_all(f"h{i}")) for i in range(1, 7))

        # count the word frequency
        words_count = re.findall(r"\b[a-zA-Z]+\b", text.lower())
        word_frequency = Counter(words_count)

        # top 10 frequent words 


        # find file size
        size = os.path.getsize(file_path)

        return {
            "File": os.path.basename(file_path),
            "words": words,
            "links": links,
            "images": images,
            "headings": headings,
            "file_size": size,
            "top_words": word_frequency.most_common(10)
        }
