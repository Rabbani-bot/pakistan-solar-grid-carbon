"""Power-sector carbon accounting helpers.

Life-cycle emission factors (g CO2-eq/kWh) are IPCC AR5 WGIII Annex III medians
(Schlömer et al., 2014); oil uses the commonly applied 650 g/kWh.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit

EF = {"coal": 820, "gas": 490, "oil": 650, "biofuel": 230, "hydro": 24,
      "nuclear": 12, "solar": 48, "wind": 11}
SOURCES = list(EF)


def emissions_mt(gen_twh: pd.DataFrame) -> pd.DataFrame:
    """Life-cycle emissions by source in Mt CO2-eq (TWh x g/kWh / 1000)."""
    return pd.DataFrame({s: gen_twh[s] * EF[s] / 1000 for s in SOURCES}, index=gen_twh.index)


def carbon_intensity(gen_twh: pd.DataFrame) -> pd.Series:
    """Generation-weighted grid intensity, g CO2-eq/kWh."""
    return emissions_mt(gen_twh).sum(axis=1) * 1000 / gen_twh[SOURCES].sum(axis=1)


def logistic(t, k, t0, cap):
    return cap / (1 + np.exp(-k * (t - t0)))


def fit_logistic(years, share, cap_bounds=(20, 80)):
    """Fit an S-curve to a share series (%); returns (k, t0, cap)."""
    p0 = [0.5, years.max(), np.mean(cap_bounds)]
    bounds = ([0.01, years.min(), cap_bounds[0]], [3, years.max() + 15, cap_bounds[1]])
    popt, _ = curve_fit(logistic, years, share, p0=p0, bounds=bounds, maxfev=20000)
    return popt
