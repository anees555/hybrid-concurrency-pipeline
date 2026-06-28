from pathlib import Path


def generate_report(results):
    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)
    report_path = reports_dir / "report.txt"

    total_files = len(results)
    total_words = sum(item["words"] for item in results)
    total_links = sum(item["links"] for item in results)
    total_images = sum(item["images"] for item in results)
    total_headings = sum(item["headings"] for item in results)
    total_size = sum(item["file_size"] for item in results)

    lines = [
        "Concurrent Web Pipeline Report",
        f"Files analyzed: {total_files}",
        f"Total words: {total_words}",
        f"Total links: {total_links}",
        f"Total images: {total_images}",
        f"Total headings: {total_headings}",
        f"Total file size: {total_size} bytes",
        "",
        "Per-file details:",
    ]

    for item in results:
        lines.append(
            f"- {item['File']}: words={item['words']}, links={item['links']}, "
            f"images={item['images']}, headings={item['headings']}, size={item['file_size']} bytes"
        )
        top_words = ", ".join(f"{word} ({count})" for word, count in item["top_words"])
        lines.append(f"  Top words: {top_words}")

    report_path.write_text("\n".join(lines), encoding="utf-8")

    print(f"Report saved to: {report_path}")
    print(f"Files analyzed: {total_files}")
    print(f"Total words: {total_words}")
    print(f"Total links: {total_links}")
    print(f"Total images: {total_images}")

    return str(report_path)