"""Download the open-source FinanceBench files used for evaluation."""

from pathlib import Path

import httpx2

BASE_URL = "https://raw.githubusercontent.com/patronus-ai/financebench/main/data"
FILES = [
    "financebench_open_source.jsonl",
    "financebench_document_information.jsonl",
]
OUTPUT_DIR = Path("data/financebench")

def download_file(name: str) -> Path:
    """Download one file, unless it already exists."""
    path = OUTPUT_DIR / name
    if path.exists():
        return path
    response = httpx2.get(f"{BASE_URL}/{name}", timeout=60)
    #stop if the request failed
    response.raise_for_status()
    path.write_bytes(response.content)
    return path

def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for name in FILES:
        path = download_file(name)
        lines = path.read_text(encoding="utf-8").splitlines()
        print(f"{name}: {len(lines)} lines")


if __name__ == "__main__":
    main()