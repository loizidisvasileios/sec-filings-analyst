"""Download the SEC filings listed in the corpus catalogue."""

import csv
from pathlib import Path

from edgar import get_by_accession_number

CATALOGUE_PATH = Path("corpus/filings.csv")
FILINGS_DIR = Path("data/filings")


def read_catalogue(path: Path) -> list[dict[str, str]]:
    """Read the catalogue, one dictionary per filing."""
    with path.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def download_filing(row: dict[str, str]) -> bool:
    """Save a filing's main document, and its exhibit if listed.

    Returns False if the files are already on disk.
    """
    doc_name, exhibit = row["doc_name"], row["exhibits"]
    main_path = FILINGS_DIR / f"{doc_name}.html"
    exhibit_path = FILINGS_DIR / f"{doc_name}_{exhibit}.html"
    if main_path.exists() and (not exhibit or exhibit_path.exists()):
        return False

    filing = get_by_accession_number(row["accession_no"])
    if filing is None:
        raise ValueError(
            f"{doc_name}: accession number {row['accession_no']} not found"
        )

    if filing.form != row["form"]:
        raise ValueError(f"{doc_name}: expected {row['form']}, found {filing.form}")

    html = filing.html()
    if html is None:
        raise ValueError(f"{doc_name}: no HTML document")
    main_path.write_text(html, encoding="utf-8")

    if exhibit:
        attachment = next(a for a in filing.attachments if a.document_type == exhibit)
        exhibit_path.write_text(attachment.download(), encoding="utf-8")
    return True


def ingest() -> None:
    """Download every filing in the catalogue that is not on disk yet."""
    FILINGS_DIR.mkdir(parents=True, exist_ok=True)
    rows = read_catalogue(CATALOGUE_PATH)

    downloaded = 0
    for row in rows:
        if download_filing(row):
            downloaded += 1
            print(f"Downloaded {row['doc_name']}")

    print(
        f"{len(rows)} filings: {downloaded} downloaded, {len(rows) - downloaded} already present"
    )
