# Draws figures/concentration_curves.png from the saved results in outputs/.
# Run from the repo root after main.py: python scripts/make_figure.py
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
results = pd.read_csv(ROOT / "outputs" / "reactor_results.csv")
cases = pd.read_csv(ROOT / "inputs" / "cases.csv").set_index("case_id")

# one color and marker per case, so the lines stay distinct in grey print
STYLE = {
    "zero_order": ("#1b9e77", "s"),
    "first_order": ("#d95f02", "o"),
    "second_order": ("#7570b3", "^"),
}

fig, (ax_c, ax_e) = plt.subplots(1, 2, figsize=(11, 4.2))

for case_id, (color, marker) in STYLE.items():
    rows = results[results["case_id"] == case_id]
    order = int(cases.loc[case_id, "reaction_order"])
    k = cases.loc[case_id, "rate_constant"]
    label = f"order {order}, k = {k:g}"
    ax_c.plot(rows["time_s"], rows["analytical_concentration_mol_L"], color=color, lw=1.5)
    ax_c.plot(rows["time_s"].iloc[::9], rows["concentration_mol_L"].iloc[::9],
              ls="none", marker=marker, color=color, ms=5, label=label)
    diff = (rows["concentration_mol_L"] - rows["analytical_concentration_mol_L"]).abs()
    diff = diff.where(diff > 0, np.nan)  # exact matches cannot show on a log axis
    ax_e.plot(rows["time_s"], diff, color=color, marker=marker, ms=3, lw=1, label=label)

ax_c.set_xlabel("Time (s)")
ax_c.set_ylabel("Concentration (mol/L)")
ax_c.set_title("Solver points (markers) on exact curves (lines)")
ax_c.legend(frameon=False)

ax_e.set_yscale("log")
ax_e.set_xlabel("Time (s)")
ax_e.set_ylabel("|solver - exact| (mol/L)")
ax_e.set_title("Difference from the exact formula at each saved time")
ax_e.legend(frameon=False)

for ax in (ax_c, ax_e):
    ax.spines[["top", "right"]].set_visible(False)

fig.tight_layout()
fig.savefig(ROOT / "figures" / "concentration_curves.png", dpi=200)
