# Concurrent Web Pipeline

A high-performance Python project demonstrating the practical use of **AsyncIO**, **Multithreading**, and **Multiprocessing** by building a concurrent web processing pipeline.

The project downloads multiple websites concurrently, stores their HTML pages, analyzes the downloaded content in parallel, and generates useful statistics for each website.

##  Project Overview

This project is designed to demonstrate **when and why different concurrency models should be used** instead of using a single approach for every task.

The workflow follows the principle of choosing the most suitable concurrency model for each stage.

```text
                urls.txt
                    │
                    ▼
          Read Website URLs
                    │
                    ▼
     AsyncIO - Download Websites
                    │
                    ▼
 ThreadPoolExecutor - Save HTML Files
                    │
                    ▼
 ProcessPoolExecutor - Analyze HTML
                    │
                    ▼
          Generate Final Report
```


Goal is to distinguish the usecase of:

- AsyncIO
- Multithreading
- Multiprocessing




# Features

  Read multiple website URLs from a text file 
  Download websites concurrently using AsyncIO
  Save downloaded HTML files using multithreading
  Analyze HTML pages using multiprocessing
  Count useful website statistics
  Generate a summarized report


# Technologies Used

- Python 3.12+
- asyncio
- aiohttp
- concurrent.futures
- BeautifulSoup4
- collections.Counter


# Project Structure

```
concurrent-web-pipeline/
│
├── analyzer.py
├── downloader.py
├── file_manager.py
├── main.py
├── report.py
├── urls.txt
│
├── downloads/
│
└── README.md
```


# Workflow

## 1. Read URLs

The application reads website URLs from **urls.txt**.

Example:

```text
https://python.org
https://github.com
https://openai.com
https://wikipedia.org
```


## 2. Download Websites (AsyncIO)

This stage is implemented using **AsyncIO** and **aiohttp**.

Downloading websites is an **I/O-bound** operation because most of the execution time is spent waiting for network responses.

Instead of downloading one website after another, AsyncIO starts multiple download tasks concurrently.

### Why AsyncIO?

- Non-blocking I/O
- Efficient handling of network requests
- Minimal memory overhead
- Faster downloading of multiple websites


## 3. Save HTML Files (Multithreading)

After downloading, each HTML page is saved into the **downloads/** directory.

Saving files is an I/O-bound operation.

Therefore, multiple threads can write different files simultaneously without blocking one another.

### Why Multithreading?

- File writing is I/O-bound
- Threads share memory efficiently
- Lightweight compared to processes


## 4. Analyze HTML Files (Multiprocessing)

Each downloaded HTML file is analyzed independently.

This stage uses **ProcessPoolExecutor** because HTML parsing and text analysis become CPU-intensive when processing many websites.

Each process analyzes one HTML file independently.

### Why Multiprocessing?

- Utilizes multiple CPU cores
- Bypasses Python's Global Interpreter Lock (GIL)
- Suitable for CPU-bound workloads


# HTML Analysis

Each HTML page is analyzed to extract useful statistics.

The analyzer computes:

- Total number of words
- Number of hyperlinks (`<a>`)
- Number of images (`<img>`)
- Number of headings (`<h1>`–`<h6>`)
- HTML file size
- Top 10 most frequent words

Example output:

```python
{
    "File": "python_org.html",
    "words": 12543,
    "links": 148,
    "images": 24,
    "headings": 37,
    "file_size": 287645,
    "top_words": [
        ("python", 534),
        ("library", 241),
        ("package", 193)
    ]
}
```

---

# Concurrency Model Used

| Stage | Concurrency Model | Reason |
|--------|-------------------|--------|
| Read URLs | Sequential | Very small operation |
| Download Websites | AsyncIO | Network I/O-bound |
| Save HTML Files | Multithreading | File I/O-bound |
| Analyze HTML | Multiprocessing | CPU-bound |

---

# Current Progress

- [x] Project structure
- [x] URL reader
- [x] Async downloader
- [x] File manager
- [x] HTML analyzer
- [ ] Report generation
- [ ] Performance benchmarking
- [ ] Logging
- [ ] Error handling improvements


# Future Improvements

- Export report as JSON
- Export report as CSV
- Export report as PDF
- Website response time analysis
- Keyword extraction
- HTML metadata extraction
- SEO statistics
- Logging system
- Progress bar
- Command-line interface (CLI)

---

# Learning Objectives

This project demonstrates:

- Async programming with AsyncIO
- HTTP requests using aiohttp
- ThreadPoolExecutor
- ProcessPoolExecutor
- HTML parsing with BeautifulSoup
- Python concurrency best practices
- Choosing the correct concurrency model based on workload


# License

This project is intended for educational and learning purposes.