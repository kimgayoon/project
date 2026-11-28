# scripts/p2_compare.py
import os, numpy as np, pandas as pd, matplotlib.pyplot as plt
from glob import glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROC = os.path.join(ROOT, "data", "processed")
FIG = os.path.join(ROOT, "figures"); os.makedirs(FIG, exist_ok=True)

def metrics(k):
    hip = (k[:, 23, 1] + k[:, 24, 1]) / 2
    foot = np.minimum(k[:, 31, 1], k[:, 32, 1])
    return {"jitter (mean accel)": np.linalg.norm(np.diff(k, 2, axis=0), axis=-1).mean(),
            "hip height std": hip.std(),
            "foot height range": foot.max() - foot.min(),
            "below-ground frames %": 100 * np.mean(foot < -0.01)}

for rp in glob(f"{PROC}/*_raw.npy"):
    base = os.path.basename(rp)[:-8]
    raw = np.load(rp); tgt = np.load(f"{PROC}/{base}_target.npy")

    table = pd.DataFrame({"Raw": metrics(raw), "Processed": metrics(tgt)}).round(4)
    print(f"\n=== {base} ===\n{table}")
    table.to_csv(f"{FIG}/{base}_metrics.csv")

    t = np.arange(len(raw))
    fig, ax = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
    for n, k in [("Raw", raw), ("Processed", tgt)]:
        ax[0].plot(t, (k[:, 23, 1] + k[:, 24, 1]) / 2, label=n, lw=1.2)
        ax[1].plot(t, np.minimum(k[:, 31, 1], k[:, 32, 1]), label=n, lw=1.2)
    ax[0].set_ylabel("Hip height (y)"); ax[1].set_ylabel("Lowest foot (y)")
    ax[1].set_xlabel("frame"); ax[0].legend(); plt.tight_layout()
    plt.savefig(f"{FIG}/{base}_height.png", dpi=200); plt.close()
