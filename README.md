# Weibo-based Sentiment Indicator for Urban Vitality

This project uses Weibo posts to build a simple **sentiment-based indicator of urban vitality**.

Pipeline (current version):

1. Crawl Weibo posts related to a target area (city / district).
2. Clean the text (remove URLs, mentions, emoji, noise).
3. Run sentiment analysis:
   - Baseline: **SnowNLP** (classic lexicon + Naive Bayes).
   - Modern baseline: a **Chinese BERT / RoBERTa sentiment model** from HuggingFace.
4. Aggregate sentiment scores by time and (if available) area, as one dimension of an **urban vitality index**.

This repository focuses on the **text & sentiment analysis part** of a broader project on walkability and vitality in Hong Kong / Hangzhou.

## Status

- [ ] Upload cleaned Weibo sample data
- [ ] Add SnowNLP sentiment notebook
- [ ] Add BERT sentiment baseline
- [ ] Write basic result plots (time / area)

## Folder plan

Planned structure:

- `data/raw/` – raw Weibo samples (anonymized)
- `data/processed/` – cleaned text samples
- `data/sentiment_results_sample.csv` – sample sentiment results
- `notebooks/` – Jupyter notebooks:
  - `02_clean_weibo_text.ipynb`
  - `03_sentiment_snownlp.ipynb`
  - `04_sentiment_bert_baseline.ipynb`
- `src/` – reusable Python scripts:
  - `clean_text.py`
  - `sentiment_snownlp.py`
  - `sentiment_bert.py`

