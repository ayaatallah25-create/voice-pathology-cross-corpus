"""SVD: were healthy speakers and patients recorded on the same days?

Uses only the metadata file shipped with the `sbvoicedb` package (no audio, no model scores).
Run: pip install sbvoicedb pandas numpy; python scripts/svd_recording_dates.py
"""
import importlib.util
import os

import numpy as np
import pandas as pd

pkg = os.path.dirname(importlib.util.find_spec("sbvoicedb").origin)
d = pd.read_csv(os.path.join(pkg, "summary.csv"), encoding="utf-8-sig")
d = d[d.AufnahmeID <= 2611]  # the 182 sessions above 2611 have no audio in the public archive (Zenodo 16874898)
day = pd.factorize(d.AufnahmeDatum)[0]
healthy = (d.AufnahmeTyp == "n").to_numpy()


def alone(h):
    """Share of healthy (patient) sessions on days without any patient (healthy) session."""
    nh, npat = np.bincount(day, h), np.bincount(day, ~h)
    return (npat[day][h] == 0).mean(), (nh[day][~h] == 0).mean()


a, b = alone(healthy)
rng = np.random.default_rng(0)
null = np.array([alone(rng.permutation(healthy)) for _ in range(2000)])
print(f"sessions: {healthy.sum()} healthy, {(~healthy).sum()} patients, {day.max() + 1} days")
print(f"healthy sessions on days without a patient: {a:.3f} (chance: mean {null[:, 0].mean():.3f}, max {null[:, 0].max():.3f})")
print(f"patient sessions on days without a healthy speaker: {b:.3f} (chance: mean {null[:, 1].mean():.3f}, max {null[:, 1].max():.3f})")
