# src/visualize_sentiment.py

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


def load_data():
    hz_path = Path("data/results/weibo_sentiment_hz.csv")
    hk_path = Path("data/results/weibo_sentiment_hk.csv")

    df_hz = pd.read_csv(hz_path)
    df_hz["city"] = "Hangzhou"

    df_hk = pd.read_csv(hk_path)
    df_hk["city"] = "HongKong"

    return df_hz, df_hk


def plot_sentiment_hist(df_hz, df_hk):
    plt.figure(figsize=(8, 5))

    plt.hist(
        df_hz["sentiment_score"],
        bins=20,
        alpha=0.5,
        label="Hangzhou",
    )
    plt.hist(
        df_hk["sentiment_score"],
        bins=20,
        alpha=0.5,
        label="HongKong",
    )

    plt.xlabel("Sentiment score (SnowNLP)")
    plt.ylabel("Frequency")
    plt.title("Sentiment score distribution: Hangzhou vs HongKong")
    plt.legend()

    out_path = Path("figures/sentiment_hist.png")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(out_path, dpi=300)
    plt.close()
    print(f"直方图已保存到: {out_path}")


def plot_label_proportions(df_hz, df_hk):
    freq_hz = df_hz["sentiment_label"].value_counts(normalize=True)
    freq_hk = df_hk["sentiment_label"].value_counts(normalize=True)

    labels = ["positive", "neutral", "negative"]
    hz_vals = [freq_hz.get(l, 0) for l in labels]
    hk_vals = [freq_hk.get(l, 0) for l in labels]

    x = range(len(labels))
    width = 0.35

    plt.figure(figsize=(8, 5))

    plt.bar(
        [i - width / 2 for i in x],
        hz_vals,
        width=width,
        label="Hangzhou",
    )
    plt.bar(
        [i + width / 2 for i in x],
        hk_vals,
        width=width,
        label="HongKong",
    )

    plt.xticks(list(x), labels)
    plt.ylabel("Proportion")
    plt.title("Sentiment label proportions")
    plt.legend()

    out_path = Path("figures/sentiment_labels_bar.png")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(out_path, dpi=300)
    plt.close()
    print(f"情绪标签柱状图已保存到: {out_path}")


if __name__ == "__main__":
    df_hz, df_hk = load_data()
    plot_sentiment_hist(df_hz, df_hk)
    plot_label_proportions(df_hz, df_hk)
