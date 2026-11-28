# scripts/p5_plot_wrist.py
import os, numpy as np, matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROC = os.path.join(ROOT, "data", "processed")
FIG = os.path.join(ROOT, "figures"); os.makedirs(FIG, exist_ok=True)
NAME = "i_want_you_back_#YUSHI_#NCTWISH"

before = np.load(f"{PROC}/{NAME}_target.npy")      # 개선 전 (제공된 후처리)
after = np.load(f"{PROC}/{NAME}_smoothed.npy")     # 개선 후 (+ smoothing)
t = np.arange(len(before))

# 그래프 1: 오른손목 x / y / z 궤적
fig, ax = plt.subplots(3, 1, figsize=(10, 6), sharex=True)
for c, n in enumerate("xyz"):
    ax[c].plot(t, before[:, 16, c], lw=1.0, alpha=.7, label="Before (Provided)")
    ax[c].plot(t, after[:, 16, c], lw=1.6, label="After (+ Smoothing)")
    ax[c].set_ylabel(n)
ax[0].legend(loc="upper right"); ax[0].set_title("Right wrist")
ax[2].set_xlabel("frame"); plt.tight_layout()
plt.savefig(f"{FIG}/{NAME}_wrist_before_after.png", dpi=200); plt.close()

# 그래프 2: 확대 (프레임 100~160) - 떨림 차이가 잘 보임
s, e = 100, 160
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(t[s:e], before[s:e, 16, 2], "o-", ms=3, lw=1, alpha=.7, label="Before (Provided)")
ax.plot(t[s:e], after[s:e, 16, 2], lw=2, label="After (+ Smoothing)")
ax.set_xlabel("frame"); ax.set_ylabel("z"); ax.set_title("Right wrist z (zoom)")
ax.legend(); plt.tight_layout()
plt.savefig(f"{FIG}/{NAME}_wrist_zoom.png", dpi=200); plt.close()
