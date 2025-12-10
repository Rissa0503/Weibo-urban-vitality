# Weibo-based Sentiment Indicator for Urban Vibrancy

This repo is a small spin-off from my 3rd-year urban planning course paper  
*(loosely translated) “Measuring urban vibrancy with entropy-based composite indices”*  

In that project I built a composite **urban vibrancy index** from several
dimensions (walkability metrics, POI/land-use mix, Baidu heat maps, etc.).
Here I only keep **one module**: constructing a **Weibo-based sentiment
indicator**. Hangzhou and Hong Kong are used as two example cities to test
this indicator.

---

## What this repo does

- collect Weibo posts for each city  
  `(user, time, text, share, like, comment)`  
- clean the Chinese text and keep a `text_clean` field
- apply two sentiment models
  - **SnowNLP** – lexicon-based Chinese sentiment baseline  
  - **BERT / RoBERTa** – HuggingFace model
    `uer/roberta-base-finetuned-jd-binary-chinese`
- turn scores into three labels  
  `positive / neutral / negative` (thresholds: 0.6 / 0.4)
- visualise the sentiment distributions for the two cities
  and compare the two methods

In short, both methods suggest that Weibo posts in the sampled period
are mostly positive in both cities. SnowNLP tends to produce more
extreme 0/1 scores and a higher negative ratio, while the BERT model
gives smoother distributions and fewer strongly negative posts.

---

## Layout

- `data/processed/` – cleaned Weibo text for Hangzhou & Hong Kong
- `data/results/` – sentiment scores & labels from SnowNLP and BERT
- `src/`
  - `clean_weibo.py` – text cleaning
  - `sentiment_snownlp.py` – SnowNLP sentiment
  - `sentiment_bert.py` – BERT sentiment
  - `visualize_sentiment*.py` – simple plots
- `figures/` – PNG plots for the report  
  (SnowNLP vs BERT histograms and label proportions)
