"""Regenerate descriptive distance sweep plots from the committed CSV."""
from pathlib import Path
import csv
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
with (root / "measurements.csv").open(newline="") as f:
    rows = sorted(csv.DictReader(f), key=lambda r: float(r["distance_cm"]))
d = [float(r["distance_cm"]) for r in rows]
fig, ax = plt.subplots(figsize=(7, 4))
for key, label in [("on_vpp_uv", "Pinger ON"), ("off_vpp_uv", "Pinger OFF")]:
    ax.plot(d, [float(r[key]) for r in rows], "o-", label=label)
ax.set(xlabel="Distance (cm)", ylabel="Receiver peak-to-peak voltage (µV)", title="Single-hydrophone air bench test")
ax.set_ylim(bottom=0)
ax.legend()
fig.tight_layout()
out = root / "plots"
out.mkdir(exist_ok=True)
for ext in ("png", "svg"):
    fig.savefig(out / f"distance_response.{ext}", dpi=300)
plt.close(fig)
