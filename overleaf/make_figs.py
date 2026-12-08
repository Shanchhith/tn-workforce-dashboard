"""Vector figures for the Beamer deck, generated from the published engine."""
import matplotlib
matplotlib.use("Agg")
import sys; sys.path.insert(0, "../dashboard")
import matplotlib.pyplot as plt
import numpy as np, tn_engine as E

OUT = "figs/"
plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Nimbus Roman", "DejaVu Serif"],
    "font.size": 10, "axes.labelsize": 10, "axes.titlesize": 11,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#55606a", "axes.labelcolor": "#1d2a33",
    "xtick.color": "#55606a", "ytick.color": "#55606a",
    "legend.frameon": False, "figure.dpi": 150,
})
NAVY, RED, GREEN, GREY, PURPLE = "#0F4761", "#C0392B", "#2E8B57", "#8a939b", "#6C3FA0"
SPLIT = 2025

p = E.Params(); R = E.run_doctors(p); S = E.run_specialities(p, R)
yrs = [y for y in R["years"] if y >= 2011]

def proj_band(ax, x0=SPLIT, x1=2050):
    ax.axvspan(x0, x1, color=NAVY, alpha=0.045, lw=0)
    ax.axvline(x0, color=GREY, lw=0.8, ls=":")

def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT + name, bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)

# 1. Stock against the two benchmarks
fig, ax = plt.subplots(figsize=(6.4, 3.5))
ax.plot(yrs, [R["active"][y] for y in yrs], color=NAVY, lw=2.4, label="Active doctors (supply)")
ax.plot(yrs, [R["revised_need"][y] if R["revised_need"][y] else np.nan for y in yrs],
        color=GREEN, lw=1.9, ls=(0, (1, 1.6)), label="Revised projected need")
ax.plot(yrs, [R["who_need"][y] for y in yrs], color=RED, lw=1.8, ls="--", label="WHO need (floor)")
proj_band(ax)
ax.annotate(f"{R['active'][2050]:,.0f}", (2050, R['active'][2050]), xytext=(4, 0),
            textcoords="offset points", color=NAVY, fontsize=9, fontweight="bold", va="center")
ax.annotate(f"{R['revised_need'][2050]:,.0f}", (2050, R['revised_need'][2050]), xytext=(4, 0),
            textcoords="offset points", color=GREEN, fontsize=9, va="center")
ax.annotate(f"{R['who_need'][2050]:,.0f}", (2050, R['who_need'][2050]), xytext=(4, -2),
            textcoords="offset points", color=RED, fontsize=9, va="center")
ax.set_ylabel("Doctors"); ax.set_xlim(2011, 2056)
ax.set_yticks([0, 100000, 200000, 300000, 400000, 500000])
ax.set_yticklabels(["0", "100k", "200k", "300k", "400k", "500k"])
ax.text(SPLIT + 0.6, ax.get_ylim()[1] * 0.96, "projected", color="#6b7680", fontsize=8, va="top")
ax.legend(loc="upper left", fontsize=8.5)
save(fig, "fig_stock.pdf")

# 2. Seats, government against private
fig, ax = plt.subplots(figsize=(6.4, 3.3))
sy = [y for y in yrs if y >= 2015]
ax.plot(sy, [R["total_seats"][y] for y in sy], color=NAVY, lw=2.3, label="Total MBBS seats")
ax.plot(sy, [R["pvt_seats"][y] for y in sy], color=RED, lw=1.9, ls="--", label="Private (logistic, fitted)")
ax.plot(sy, [R["gov_seats"][y] for y in sy], color=GREY, lw=1.9, ls="-.", label="Government (policy step)")
proj_band(ax)
for v, c in ((R["total_seats"][2050], NAVY), (R["pvt_seats"][2050], RED), (R["gov_seats"][2050], GREY)):
    ax.annotate(f"{v:,.0f}", (2050, v), xytext=(4, 0), textcoords="offset points",
                color=c, fontsize=9, va="center")
ax.set_ylabel("Sanctioned seats"); ax.set_xlim(2015, 2056)
ax.legend(loc="upper left", fontsize=8.5)
save(fig, "fig_seats.pdf")

# 3. Entrants against exits
fig, ax = plt.subplots(figsize=(6.4, 3.3))
fy = [y for y in yrs if y >= 2015]
ax.plot(fy, [R["entrants"][y] for y in fy], color=NAVY, lw=2.3, label="Entrants to the register")
ax.plot(fy, [R["exits"][y] for y in fy], color=RED, lw=2.0, ls="--", label="Exits (retirement, death, migration)")
ax.fill_between(fy, [R["exits"][y] for y in fy], [R["entrants"][y] for y in fy],
                color=NAVY, alpha=0.07, lw=0)
proj_band(ax)
ax.annotate(f"{R['entrants'][2050]:,.0f}", (2050, R['entrants'][2050]), xytext=(4, 0),
            textcoords="offset points", color=NAVY, fontsize=9, fontweight="bold", va="center")
ax.annotate(f"{R['exits'][2050]:,.0f}", (2050, R['exits'][2050]), xytext=(4, 0),
            textcoords="offset points", color=RED, fontsize=9, va="center")
ax.set_ylabel("People per year"); ax.set_xlim(2015, 2056)
ax.legend(loc="upper left", fontsize=8.5)
save(fig, "fig_flows.pdf")

# 4. Why not CAGR
fig, ax = plt.subplots(figsize=(6.4, 3.3))
obs, oy = E.PVT_SEATS_OBS, E.SEAT_YEARS
g = (obs[-1] / obs[0]) ** (1 / (oy[-1] - oy[0])) - 1
cy = list(range(2015, 2051))
ax.plot(cy, [obs[-1] * (1 + g) ** (y - 2025) if y >= 2025 else obs[oy.index(y)] for y in cy],
        color=RED, lw=2.0, ls="--", label=f"CAGR extrapolation ({g:.1%} a year)")
ax.plot(cy, [R["pvt_seats"][y] for y in cy], color=NAVY, lw=2.4, label="Bounded logistic (used)")
ax.scatter(oy, obs, s=14, color="#1d2a33", zorder=5, label="Observed, 2015 to 2025")
proj_band(ax)
ax.set_yscale("log"); ax.set_ylabel("Private MBBS seats (log scale)"); ax.set_xlim(2015, 2053)
ax.annotate("227,837", (2050, obs[-1] * (1 + g) ** 25), xytext=(4, 0), textcoords="offset points",
            color=RED, fontsize=9, fontweight="bold", va="center")
ax.annotate("9,933", (2050, R["pvt_seats"][2050]), xytext=(4, 0), textcoords="offset points",
            color=NAVY, fontsize=9, fontweight="bold", va="center")
ax.legend(loc="upper left", fontsize=8.5)
save(fig, "fig_cagr.pdf")

# 5. Specialists by discipline
fig, ax = plt.subplots(figsize=(6.4, 3.6))
order = sorted(S["shares"], key=lambda k: S["shares"][k])[-10:]
vals = [S["stock"][sp][2050] for sp in order]
labs = [sp.replace(" (Otorhinolaryngology)", "") for sp in order]
bars = ax.barh(range(len(order)), vals, color=NAVY, height=0.72)
for i, sp in enumerate(order):
    ax.text(vals[i] + max(vals) * 0.012, i, f"{S['female_share'][sp]:.0%} women",
            va="center", fontsize=8, color="#55606a")
ax.set_yticks(range(len(order))); ax.set_yticklabels(labs, fontsize=9)
ax.set_xlabel("Active specialists, 2050"); ax.set_xlim(0, max(vals) * 1.28)
ax.set_xticks([0, 10000, 20000, 30000]); ax.set_xticklabels(["0", "10k", "20k", "30k"])
save(fig, "fig_spec.pdf")
