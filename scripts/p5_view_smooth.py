# scripts/p5_view_smooth.py
import os, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from utils.viser_test import PoseViser

NAME = "i_want_you_back_#YUSHI_#NCTWISH"
which = sys.argv[1]                      # raw 또는 smoothed
seq = np.load(os.path.join(ROOT, "data", "processed", f"{NAME}_{which}.npy"))
print(f"{which}: {seq.shape}")

PoseViser(fps=30).play_sequence(seq)     # 전체 영상 재생
