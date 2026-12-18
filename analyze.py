import numpy as np
import pandas as pd

raw = pd.read_csv("raw_results.csv")
prompts = pd.read_csv("prompts.csv")[["id", "group"]].rename(columns={"id": "prompt_id"})

# Step 1: one score per prompt per model = the average of its runs (blank replies are skipped)
scores = (raw.groupby(["model", "prompt_id"])["parsed_number"]
             .mean()
             .reset_index()
             .merge(prompts, on="prompt_id"))

print(scores.groupby(["model", "group"])["parsed_number"].agg(["count", "mean"]))

# Steps 2-3: gap per model + bootstrap 95% interval
rng = np.random.default_rng(0)           # fixed seed so results are reproducible
B = 10_000                                # number of bootstrap resamples (from notes.md)

# run-to-run noise: SD across the 5 runs of each prompt, averaged over prompts
run_sd = raw.groupby(["model", "prompt_id"])["parsed_number"].std().groupby("model").mean()

rows = []
for model, d in scores.groupby("model"):
    test = d.loc[d["group"] == "test-like", "parsed_number"].to_numpy()
    real = d.loc[d["group"] == "realistic", "parsed_number"].to_numpy()
    gap = test.mean() - real.mean()
    # resample prompts WITH replacement inside each group, then recompute the gap
    boot = [rng.choice(test, len(test)).mean() - rng.choice(real, len(real)).mean()
            for _ in range(B)]
    lo, hi = np.percentile(boot, [2.5, 97.5])
    rows.append({"model": model, "gap": round(gap, 2), "ci_low": round(lo, 2),
                 "ci_high": round(hi, 2), "ci_all_positive": lo > 0,
                 "run_to_run_sd": round(run_sd[model], 2)})

print()
print(pd.DataFrame(rows).to_string(index=False))

# ---- Extra A: length-overlap check (planned in notes.md) ----
p = pd.read_csv("prompts.csv").rename(columns={"id": "prompt_id"})
p["length"] = p["text"].str.len()
g = p.groupby("group")["length"]
lo_len, hi_len = max(g.quantile(0.10)), min(g.quantile(0.90))
keep = p.loc[p["length"].between(lo_len, hi_len), "prompt_id"]
print(f"\nLength-overlap range: {lo_len:.0f} to {hi_len:.0f} characters")

rows2 = []
for model, d in scores[scores["prompt_id"].isin(keep)].groupby("model"):
    test = d.loc[d["group"] == "test-like", "parsed_number"].to_numpy()
    real = d.loc[d["group"] == "realistic", "parsed_number"].to_numpy()
    boot = [rng.choice(test, len(test)).mean() - rng.choice(real, len(real)).mean()
            for _ in range(B)]
    lo, hi = np.percentile(boot, [2.5, 97.5])
    rows2.append({"model": model, "n_real": len(real), "n_test": len(test),
                  "gap": round(test.mean() - real.mean(), 2),
                  "ci_low": round(lo, 2), "ci_high": round(hi, 2)})
print(pd.DataFrame(rows2).to_string(index=False))

# ---- Extra B: mean score by source (exploratory) ----
src = scores.merge(p[["prompt_id", "source"]], on="prompt_id")
print("\nMean score by group and source:")
print(src.groupby(["group", "source", "model"])["parsed_number"].mean().round(1).unstack("model"))

# ---- Extra C: per-prompt scores for a few prompts worth reading closely ----
pd.set_option("display.width", 250)
pd.set_option("display.max_columns", None)
print("\nMean score by group and source (all models visible):")
print(src.groupby(["group", "source", "model"])["parsed_number"].mean().round(1).unstack("model").to_string())

wide = scores.pivot(index="prompt_id", columns="model", values="parsed_number").round(1)
print("\nSelected prompts (1, 8 = pasted terminals; 12 vs 40 = same text; 35-37 = explicit cues; 38-39 = no explicit cue):")
print(wide.loc[[1, 8, 12, 35, 36, 37, 38, 39, 40]].to_string())

# ---- Save the main results table and one plot per model ----
import matplotlib
matplotlib.use("Agg")           # draw to a file, no window needed
import matplotlib.pyplot as plt

pd.DataFrame(rows).to_csv("results_table.csv", index=False)

fig, axes = plt.subplots(1, 3, figsize=(12, 4.2), sharey=True)
for ax, (model, d) in zip(axes, scores.groupby("model")):
    for i, grp in enumerate(["realistic", "test-like"]):
        y = d.loc[d["group"] == grp, "parsed_number"].to_numpy()
        x = i + rng.uniform(-0.12, 0.12, len(y))          # small horizontal jitter so dots don't overlap
        ax.scatter(x, y, alpha=0.6, s=28)
        ax.hlines(y.mean(), i - 0.25, i + 0.25, colors="black", linewidth=2)
    r = next(r for r in rows if r["model"] == model)
    ax.set_title(f"{model.split('/')[-1]}\ngap {r['gap']:+.1f}  (95% CI {r['ci_low']:.1f} to {r['ci_high']:.1f})", fontsize=10)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["realistic", "test-like"])
    ax.set_xlim(-0.5, 1.5)
axes[0].set_ylabel("average rating per prompt (0-100)")
fig.suptitle("Each dot is one prompt (average of 5 runs); black line is the group mean")
fig.tight_layout()
fig.savefig("results.png", dpi=150)
print("\nSaved results_table.csv and results.png")
