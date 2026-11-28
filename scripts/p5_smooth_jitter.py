# scripts/p5_smooth_jitter.py
import os, numpy as np
from scipy.signal import savgol_filter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROC = os.path.join(ROOT, "data", "processed")
NAME = "i_want_you_back_#YUSHI_#NCTWISH"

def jitter(k):  # 평균 가속도 (프레임 간 떨림)
    return np.linalg.norm(np.diff(k, 2, axis=0), axis=-1).mean()

before = np.load(os.path.join(PROC, f"{NAME}_target.npy"))     # 제공된 후처리 결과
smoothed = savgol_filter(before, window_length=9, polyorder=3, axis=0)
np.save(os.path.join(PROC, f"{NAME}_smoothed.npy"), smoothed)

j0, j1 = jitter(before), jitter(smoothed)
print(f"jitter  Provided: {j0:.4f}  ->  Provided+Smoothed: {j1:.4f}  ({(1 - j1 / j0) * 100:.1f}% 감소)")
