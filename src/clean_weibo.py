import pandas as pd
import re
from pathlib import Path

RAW_HZ = Path("data/raw/weibo_raw_hz.csv")
RAW_HK = Path("data/raw/weibo_raw_hk.csv")


def clean_text(text: str) -> str:
    if not isinstance(text, str):
        return ""

    t = text

    # 1)
    t = t.replace("\r", " ").replace("\n", " ")

    # 2)
    t = re.sub(r"#([^#]+)#", r"\1", t)

    # 3)
    t = re.sub(r"【([^】]+)】", r"\1", t)

    # 4)
    t = re.sub(r"[\U00010000-\U0010ffff]", "", t)

    # 5) 
    t = re.sub(r"[^\u4e00-\u9fa5A-Za-z0-9\s]", "", t)

    # 6) 
    t = re.sub(r"\s+", " ", t)

    # 7) 
    t = t.strip()

    return t


def clean_file(raw_path: Path, out_path: Path):
    print(f"Reading raw data from: {raw_path}")
    df = pd.read_csv(raw_path)

    df = df.rename(columns={"text": "text_raw"})

    df["text_clean"] = df["text_raw"].apply(clean_text)

    df = df[df["text_clean"].str.len() >= 2].copy()

    out_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, index=False, encoding="utf-8-sig")
    print(f"Cleaned data saved to: {out_path}")
    print(f"剩余条数: {len(df)}")


if __name__ == "__main__":
    clean_file(RAW_HZ, Path("data/processed/weibo_cleaned_hz.csv"))
    clean_file(RAW_HK, Path("data/processed/weibo_cleaned_hk.csv"))
    