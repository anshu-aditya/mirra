"""Generates every chart in assets/charts from the numbers below.

Market figures are published estimates (see docs/sources.md).
Mirra projections are assumptions, defined in ASSUMPTIONS, and can be changed here.

Run:  python3 scripts/make_charts.py
"""
import json
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "charts")
os.makedirs(OUT, exist_ok=True)

INK, MUTE, GRID, ACC, ACC2, ACC3 = "#15171c", "#6b7080", "#e6e8ee", "#ff6a4d", "#2f6fdb", "#1f9e74"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11, "axes.edgecolor": GRID, "axes.labelcolor": MUTE,
    "xtick.color": MUTE, "ytick.color": MUTE, "axes.spines.top": False, "axes.spines.right": False,
    "figure.facecolor": "white", "axes.facecolor": "white", "svg.fonttype": "none",
})


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), format="svg", bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)


def title(ax, t, sub):
    ax.set_title(t, loc="left", fontsize=15, color=INK, fontweight="bold", pad=26)
    ax.text(0, 1.035, sub, transform=ax.transAxes, fontsize=10, color=MUTE)


# ---------------------------------------------------------------- 1. influencer marketing
hist = {2014: 1.4, 2020: 9.7, 2024: 24.0, 2025: 32.55}          # Influencer Marketing Hub
fcst = {2025: 31.07, 2026: 40.51, 2031: 152.56}                 # Mordor Intelligence
fig, ax = plt.subplots(figsize=(9, 4.6))
ax.plot(list(hist), list(hist.values()), "-o", color=ACC, lw=2.5, label="Reported (Influencer Marketing Hub)")
ax.plot(list(fcst), list(fcst.values()), "--o", color=ACC2, lw=2, label="Forecast (Mordor Intelligence)")
for x, y in hist.items():
    off = (-10, 10) if x != 2024 else (8, -14)
    ax.annotate(f"${y:g}B", (x, y), textcoords="offset points", xytext=off, ha="right" if x != 2024 else "left", color=INK, fontsize=10)
ax.annotate("$152.6B", (2031, 152.56), textcoords="offset points", xytext=(-6, 6), ha="right", color=INK, fontsize=10)
ax.set_ylabel("US$ billion")
ax.set_xticks([2014, 2016, 2018, 2020, 2022, 2024, 2026, 2028, 2030])
ax.grid(axis="y", color=GRID)
ax.legend(frameon=False, loc="upper left")
title(ax, "Influencer marketing keeps growing fast", "Global spend, US$ billion. Two sources, shown separately.")
save(fig, "influencer-market.svg")

# ---------------------------------------------------------------- 2. smart mirror estimates disagree
sm = [("Future Market Insights", 0.64), ("Global Market Insights", 2.0), ("Fortune Business Insights", 2.95),
      ("IMARC Group", 3.7), ("Mordor Intelligence", 4.49)]
fig, ax = plt.subplots(figsize=(9, 3.8))
ax.barh([s for s, _ in sm], [v for _, v in sm], color=[GRID, GRID, GRID, GRID, ACC2], height=0.55)
for i, (_, v) in enumerate(sm):
    ax.text(v + 0.06, i, f"${v:g}B", va="center", color=INK)
ax.set_xlabel("US$ billion, 2025")
ax.spines["left"].set_visible(False)
ax.tick_params(axis="y", length=0)
title(ax, "Smart mirror market 2025: estimates range 7x", "Same market, five research firms. We plan on software revenue, not this number.")
save(fig, "smart-mirror-estimates.svg")

# ---------------------------------------------------------------- assumptions + projections
A = {
    "creators_world": 50_000_000,            # Goldman Sachs
    "sam_share": 0.10,                       # ASSUMPTION: fashion/beauty/lifestyle creators with brand deals, Europe + India
    "pro_price_year_usd": 60,                # ASSUMPTION: blended Pro ARPU ($7.99/month or $59/year)
    "mirror_price_usd": 549,                 # ASSUMPTION
    "mirror_gross_margin": 0.35,             # ASSUMPTION
    "brief_price_usd": 149,                  # ASSUMPTION: per brand pose brief / campaign
    "years": [2027, 2028, 2029, 2030, 2031],
    "free_users": [20_000, 120_000, 450_000, 1_200_000, 2_500_000],
    "pro_conversion": [0.04, 0.05, 0.06, 0.065, 0.07],
    "mirrors_sold": [200, 1_500, 5_000, 10_000, 15_000],
    "brand_briefs": [50, 600, 3_000, 9_000, 20_000],
}
pro = [round(u * c) for u, c in zip(A["free_users"], A["pro_conversion"])]
rev_sw = [p * A["pro_price_year_usd"] for p in pro]
rev_hw = [m * A["mirror_price_usd"] for m in A["mirrors_sold"]]
rev_b2b = [b * A["brief_price_usd"] for b in A["brand_briefs"]]
tam = A["creators_world"] * A["pro_price_year_usd"]
sam = tam * A["sam_share"]
som = rev_sw[-1]
proj = {"pro_users": pro, "rev_software": rev_sw, "rev_hardware": rev_hw, "rev_brand": rev_b2b,
        "rev_total": [a + b + c for a, b, c in zip(rev_sw, rev_hw, rev_b2b)], "tam": tam, "sam": sam, "som": som}
json.dump({"assumptions": A, "projection": proj}, open(os.path.join(OUT, "projection.json"), "w"), indent=2)

# 3. TAM SAM SOM
fig, ax = plt.subplots(figsize=(9, 4.4))
ax.set_aspect("equal")
for r, c, a in [(2.0, "#ffe3dc", 1), (1.25, "#ffb9a8", 1), (0.5, ACC, 1)]:
    ax.add_patch(plt.Circle((0, 0), r, color=c, alpha=a, lw=0))
ax.text(0, 1.62, f"TAM  ${tam/1e9:.1f}B / yr", ha="center", fontsize=12, color=INK, fontweight="bold")
ax.text(0, 0.82, f"SAM  ${sam/1e6:.0f}M / yr", ha="center", fontsize=12, color=INK, fontweight="bold")
ax.text(0, -0.08, f"SOM\n${som/1e6:.1f}M", ha="center", fontsize=11, color="white", fontweight="bold")
notes = [("TAM", "50M creators worldwide x $60/yr Pro plan"),
         ("SAM", "10% of them: fashion, beauty and lifestyle creators\nwith brand deals in Europe + India (assumption)"),
         ("SOM", "Year-5 target: 175k paying Pro users (about 3.5% of SAM)")]
for i, (k, t) in enumerate(notes):
    ax.text(2.5, 1.2 - i * 1.05, k, fontsize=12, fontweight="bold", color=ACC)
    ax.text(3.3, 1.2 - i * 1.05, t, fontsize=10.5, color=INK, va="top" if "\n" in t else "baseline")
ax.set_xlim(-2.1, 8.5); ax.set_ylim(-2.1, 2.1); ax.axis("off")
title(ax, "Market sizing (software only)", "Bottom-up. Creator count from Goldman Sachs; prices and shares are our assumptions.")
save(fig, "tam-sam-som.svg")

# 4. revenue projection
fig, ax = plt.subplots(figsize=(9, 4.6))
y = [str(v) for v in A["years"]]
b1 = ax.bar(y, [v / 1e6 for v in rev_sw], color=ACC, label="Pro subscriptions", width=0.6)
b2 = ax.bar(y, [v / 1e6 for v in rev_hw], bottom=[v / 1e6 for v in rev_sw], color=ACC2, label="Mirra Mirror hardware", width=0.6)
base = [(a + b) / 1e6 for a, b in zip(rev_sw, rev_hw)]
b3 = ax.bar(y, [v / 1e6 for v in rev_b2b], bottom=base, color=ACC3, label="Brand briefs (B2B)", width=0.6)
for i, t in enumerate(proj["rev_total"]):
    ax.text(i, t / 1e6 + 0.4, f"${t/1e6:.1f}M", ha="center", color=INK, fontsize=10)
ax.set_ylabel("US$ million")
ax.grid(axis="y", color=GRID); ax.set_axisbelow(True)
ax.legend(frameon=False, loc="upper left")
title(ax, "5-year revenue projection (scenario, not a forecast)", "All inputs are assumptions listed in docs/05-financial-projections.md")
save(fig, "revenue-projection.svg")

# 5. hardware BOM
bom = [("Display, 24\" IPS panel", 100), ("Raspberry Pi 5, 4 GB", 110), ("Two-way acrylic mirror", 60),
       ("Camera Module 3 Wide", 45), ("Frame and mounting", 40), ("PSU, SD card, cables", 35),
       ("LED strips + driver", 20), ("USB microphone", 15)]
bom.sort(key=lambda x: x[1])
fig, ax = plt.subplots(figsize=(9, 4.2))
ax.barh([b for b, _ in bom], [v for _, v in bom], color=ACC, height=0.55)
for i, (_, v) in enumerate(bom):
    ax.text(v + 2, i, f"${v}", va="center", color=INK)
ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0)
ax.set_xlabel("US$, single prototype")
title(ax, f"Prototype bill of materials: about ${sum(v for _, v in bom)}", "Pi 5 and camera from published prices (Dec 2026); the rest are estimates.")
save(fig, "hardware-bom.svg")

# 6. competitor price points
comp = [("HiMirror Slide (beauty)", 99), ("Amazon Echo Look (discontinued 2020)", 200),
        ("CareOS Themis (announced)", 449), ("Mirra Mirror (planned)", 549), ("CareOS Poseidon (low end)", 3000)]
fig, ax = plt.subplots(figsize=(9, 3.6))
cols = [ACC if "Mirra" in c else GRID for c, _ in comp]
ax.barh([c for c, _ in comp], [v for _, v in comp], color=cols, height=0.55)
for i, (_, v) in enumerate(comp):
    ax.text(v + 30, i, f"${v:,}", va="center", color=INK)
ax.set_xscale("log"); ax.set_xlim(60, 9000)
ax.set_xticks([100, 300, 1000, 3000]); ax.set_xticklabels(["$100", "$300", "$1,000", "$3,000"]); ax.minorticks_off()
ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0)
ax.set_xlabel("US$, log scale")
title(ax, "Where Mirra sits on price", "Launch or list prices from press coverage; Themis shown at the middle of its $399-499 range.")
save(fig, "competitor-prices.svg")

print(json.dumps(proj, indent=1))
