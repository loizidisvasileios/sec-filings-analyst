# SEC Filings Analyst

Multi-agent RAG system that answers analyst questions on SEC 10-K and 10-Q filings, with cited sources and verified numbers.

> **Status: in progress.** The data pipeline is being built. 

## What it will do

- Answer questions such as *"What was 3M's capital expenditure in FY2018?"* or *"Has Amcor's quick ratio improved?"* from the original filings.
- Retrieve with hybrid search (BM25 + embeddings), RRF fusion, cross-encoder reranking, metadata filters and parent-child chunks, with table-aware parsing.
- Split complex questions between planner, researcher and quant agents (LangGraph). Figures are calculated in code from SEC XBRL data, not by the LLM.
- Check every citation, quote and number against the source before answering.
- Expose the system as an MCP server.

## How it is evaluated

On the [FinanceBench](https://github.com/patronus-ai/financebench) benchmark, with a dev/test split by company, ablation studies and bootstrap confidence intervals. A component is kept only if it measurably improves retrieval recall or answer correctness.

## Progress

- Project setup and design : Done
- Pilot on 5 filings: HTML from EDGAR keeps sections and tables, and all 14 evidence passages were located ([notebook](notebooks/01_pilot.ipynb)) : Done
- Full corpus: 72 filings, XBRL data, chunking : In progress
- Retrieval and evaluation : In progress
- Generation and verifier : In progress
- Agents and MCP server : In progress
- Final results : In progress

## Start

Requires [uv](https://docs.astral.sh/uv/) and Docker.

```bash
uv sync
cp .env.example .env       
uv run python evaluation/download_financebench.py
uv run --env-file .env filings-analyst ingest   # SEC filings listed in corpus/filings.csv
docker compose up -d        # Qdrant
```

## Data

- Filings are public documents from [SEC EDGAR](https://www.sec.gov/edgar), downloaded by script.
- FinanceBench is used only for evaluation and is licensed CC BY-NC 4.0. It is downloaded by script and not redistributed in this repository.