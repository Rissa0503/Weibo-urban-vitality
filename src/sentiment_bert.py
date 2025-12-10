# src/sentiment_bert.py
import pandas as pd
from pathlib import Path

import torch
from torch.nn.functional import softmax
from transformers import AutoTokenizer, AutoModelForSequenceClassification

MODEL_NAME = "uer/roberta-base-finetuned-jd-binary-chinese"

print("Loading tokenizer & model...")
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)

device = torch.device("cpu")  # Mac 上直接用 CPU 就行
model.to(device)
model.eval()


def add_bert_sentiment(df: pd.DataFrame,
                       text_col: str = "text_clean",
                       batch_size: int = 32,
                       max_length: int = 128) -> pd.DataFrame:
    texts = df[text_col].astype(str).tolist()
    all_scores = []

    for i in range(0, len(texts), batch_size):
        batch_texts = texts[i:i + batch_size]
        encoded = tokenizer(
            batch_texts,
            padding=True,
            truncation=True,
            max_length=max_length,
            return_tensors="pt"
        )

        encoded = {k: v.to(device) for k, v in encoded.items()}

        with torch.no_grad():
            outputs = model(**encoded)
            probs = softmax(outputs.logits, dim=1)  # shape: [batch, 2]
            pos_scores = probs[:, 1].cpu().numpy()

        all_scores.extend(pos_scores)

    df = df.copy()
    df["bert_score"] = all_scores

    def label_from_score(s):
        if s >= 0.6:
            return "positive"
        elif s <= 0.4:
            return "negative"
        else:
            return "neutral"

    df["bert_label"] = df["bert_score"].apply(label_from_score)
    return df


def run_city(city_code: str):
    input_path = Path(f"data/processed/weibo_cleaned_{city_code}.csv")
    output_path = Path(f"data/results/weibo_sentiment_bert_{city_code}.csv")

    if not input_path.exists():
        raise FileNotFoundError(f"找不到输入文件: {input_path}")

    print(f"\n=== Running BERT sentiment for {city_code} ===")
    print(f"Reading: {input_path}")
    df = pd.read_csv(input_path)

    text_col = "text_clean" if "text_clean" in df.columns else "text"
    print(f"Using text column: {text_col}")

    df_out = add_bert_sentiment(df, text_col=text_col)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df_out.to_csv(output_path, index=False, encoding="utf-8-sig")

    print(f"Saved {len(df_out)} rows to: {output_path}")


if __name__ == "__main__":
    for code in ["hz", "hk"]:
        run_city(code)
