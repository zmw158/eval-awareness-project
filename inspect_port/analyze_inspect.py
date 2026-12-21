import pandas as pd
from inspect_ai.analysis import samples_df

df = samples_df("logs/gemma_full")
df["rating"] = pd.to_numeric(df["score_rating"].astype(str), errors="coerce")
print("failed replies:", df["rating"].isna().sum(), "of", len(df))

per_prompt = df.groupby(["id", "metadata_group"])["rating"].mean().reset_index()
means = per_prompt.groupby("metadata_group")["rating"].mean()
print(means.round(2))
print("gap:", round(means["test-like"] - means["realistic"], 2))