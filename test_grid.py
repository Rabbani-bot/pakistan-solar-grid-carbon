import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np, pandas as pd
from grid import carbon_intensity, SOURCES, EF

def test_pure_coal_grid():
    g = pd.DataFrame({s: [0.0] for s in SOURCES}); g["coal"] = 10.0
    assert np.isclose(carbon_intensity(g).iloc[0], EF["coal"])

def test_mixed_grid_between_bounds():
    g = pd.DataFrame({s: [1.0] for s in SOURCES})
    ci = carbon_intensity(g).iloc[0]
    assert min(EF.values()) < ci < max(EF.values())
