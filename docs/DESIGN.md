# Design

Multi-agent RAG system that answers questions on SEC 10-K and 10-Q filings with verified citations.

## Data

- **Knowledge base:** 72 filings (10-K and 10-Q, HTML from EDGAR) referenced by FinanceBench, plus 10-20 extra 10-Ks of the same companies.
- **Structured data:** SEC XBRL company facts.
- **Evaluation only:** 127 FinanceBench questions (31 companies) and 60 custom questions.
- A pilot on 5 filings decides between HTML and PDF. HTML is kept if at least 95% of the evidence can be located.

## Architecture

```text
question -> router -+- off topic -> refusal
                    +- simple ----> fixed pipeline -----------------------+
                    +- complex ---> planner -> researchers + quant agent  |
                                                  -> synthesizer ---------+
                                                                          |
                                         answer <- verifier <-------------+
```

## Retrieval

- **Chunking:** structure-aware, parents up to about 1,500 tokens, children about 300 tokens.
- **Tables:** kept whole. Row labels are embedded, the full table goes to BM25 and to the LLM.
- **Contextual header:** company, form, fiscal year and section are added to every chunk.
- **Search:** dense top 50 + BM25 top 50 -> RRF -> top 30 -> cross-encoder -> top 8 children -> parents up to 5,000 tokens.
- **Filters:** ticker, fiscal year, form type and section, extracted from the question and validated in code.
- **Query transformations:** multi-query, HyDE and decomposition, used only when needed.

## Agents

| Role | Responsibility |
|---|---|
| Router | Chooses refusal, pipeline or agents |
| Planner | Splits the question into sub-tasks with filters |
| Researcher | Searches filings and returns structured evidence |
| Quant | Reads XBRL values and calculates in code |
| Synthesizer | Writes the cited answer |
| Verifier | Checks citations, quotes and numbers, mostly in code |



## Evaluation

- **Split by company:** dev 51 FinanceBench + 20 custom, test 76 + 40. Test runs once, at the end.
- **Primary metrics:** all-evidence recall within 5,000 tokens, and answer correctness.
- **Main comparisons:** pipeline vs basic RAG, single agent vs pipeline, multi-agent vs single agent.
- **Statistics:** confidence intervals from bootstrap by company, with Holm correction.
- **Grading:** numeric answers in code, other answers by an LLM judge checked against 40 human labels.
- **Verifier test:** 100 corrupted and 50 correct answers.
- Results are reported with and without XBRL, and with predicted and oracle filters.

## Stack

Python, Qdrant, sentence-transformers, LangGraph, Claude Haiku 5.5 (agents), Claude Sonnet 5.5 (judge), MCP, FastAPI, Streamlit.

## Constraints

- Runs on a laptop with 16 GB RAM and no GPU.
- Paid API spend is limited to 10 USD.
- Filings and FinanceBench data are downloaded by script and not redistributed.