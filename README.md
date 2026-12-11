# Ask the 10-K

Ask plain-English questions about a public company's annual report (SEC Form 10-K) and get answers that cite the exact passages they came from.

> Status: in progress. Eval numbers and a live demo will be added as milestones land.

## Why this project

A 10-K runs 100+ pages. Analysts and investors search them by hand. This app retrieves the relevant passages and has an LLM answer **only from those passages, with citations**, so every answer can be checked. A measured eval set tracks how often it finds the right passage and answers correctly.

## Stack

- Python 3.13
- SEC EDGAR for filings (free, public)
- Local embeddings with `sentence-transformers` (no API key, no cost)
- Claude (`claude-opus-5-5`) via the official `anthropic` SDK for answers
- Flask web UI

## Roadmap

- [ ] **M1 Fetch:** download a company's latest 10-K from EDGAR and save it to `data/raw/`
- [ ] **M2 Clean and chunk:** turn the HTML into text and split it into chunks tagged with their section (e.g. Item 1A Risk Factors)
- [ ] **M3 Embed and search:** embed chunks, run top-k similarity search from the command line
- [ ] **M4 Answer with citations:** send the top chunks to Claude; answer citing chunk IDs, and say "not in the filing" when it isn't
- [ ] **M5 Eval set:** 50+ questions with known answers; measure retrieval hit rate and answer accuracy; put the numbers here
- [ ] **M6 Improve:** try one change (chunk size, keyword + vector hybrid search, reranking) and measure it against the baseline
- [ ] **M7 Web app:** Flask page showing the answer next to its highlighted source passages
- [ ] **M8 Ship:** deploy, record a demo GIF, write up what worked and what didn't

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env   # then edit .env
```

## Decisions log

| Decision | Why |
|---|---|
| Local embeddings instead of an embeddings API | Free, works offline, good enough to start; revisit if the eval shows retrieval is the weak spot |
