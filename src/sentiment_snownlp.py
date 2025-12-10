import pandas as pd
from snownlp import SnowNLP
from pathlib import Path


def get_sentiment_score(text: str) -> float:
    if not isinstance(text, str) or not text.strip():
        return 0.5
    s = SnowNLP(text)
    return s.sentiments


def label_sentiment(score: float,
                    pos_th: float = 0.6,
                    neg_th: float = 0.4) -> str:
    if score >= pos_th:
        return "positive"
    elif score <= neg_th:
        return "negative"
    return "neutral"


def run_sentiment(input_path: Path, output_path: Path):
    print(f"Reading cleaned data from: {input_path}")
    df = pd.read_csv(input_path)

    if "text_clean" not in df.columns:
        raise ValueError("找不到 text_clean 列，请先运行清洗脚本。")

    df["sentiment_score"] = df["text_clean"].apply(get_sentiment_score)
    df["sentiment_label"] = df["sentiment_score"].apply(label_sentiment)

    cols = [
        "user", "time",
        "text_clean",
        "share", "like", "comment",
        "sentiment_score", "sentiment_label",
    ]
    cols = [c for c in cols if c in df.columns]
    df_result = df[cols].copy()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    df_result.to_csv(output_path, index=False, encoding="utf-8-sig")
    print(f"Sentiment results saved to: {output_path}")
    print(f"样本条数: {len(df_result)}")


if __name__ == "__main__":
    run_sentiment(
        Path("data/processed/weibo_cleaned_hz.csv"),
        Path("data/results/sentiment_snownlp_hz.csv"),
    )

    run_sentiment(
        Path("data/processed/weibo_cleaned_hk.csv"),
        Path("data/results/sentiment_snownlp_hk.csv"),
    )
