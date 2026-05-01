"""
Therapure Biopharma - Project 1
IVIg (Intravenous Immunoglobulin 5g/10g/20g IV Infusion) Primary Immunodeficiency/CIDP Active Patient & Infusion Adherence SPC Analytics
Seed 324 | XmR + p-chart
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

rng = np.random.default_rng(324)
n_pts = 24
months = np.arange(1, n_pts + 1)
BLUE = "#1F4E79"; ORANGE = "#E36C09"; TEAL = "#00B0A8"; RED = "#C00000"; LGREY = "#F2F2F2"

xbar = 184.2; scale = 22
data_xmr = rng.normal(xbar, scale * 0.45, n_pts)
data_xmr = np.clip(data_xmr, xbar - scale * 0.8, xbar + scale * 0.8)
data_xmr[3] = 264.2; data_xmr[12] = 124.2; data_xmr[20] = 264.8
mr = np.abs(np.diff(data_xmr)); mr_bar = mr.mean(); sigma = mr_bar / 1.128
ucl_xmr = xbar + 3 * sigma; lcl_xmr = xbar - 3 * sigma

pbar = 0.724; n_p = 200
data_p = rng.normal(pbar, 0.018, n_pts)
data_p = np.clip(data_p, pbar - 0.04, pbar + 0.04)
data_p[4] = 0.614; data_p[13] = 0.844; data_p[21] = 0.624
sigma_p = np.sqrt(pbar * (1 - pbar) / n_p)
ucl_p = pbar + 3 * sigma_p; lcl_p = pbar - 3 * sigma_p

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)

for ax in (ax1, ax2):
    ax.set_facecolor(LGREY)
    ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)

ooc1 = [i for i in range(n_pts) if data_xmr[i] > ucl_xmr or data_xmr[i] < lcl_xmr]
ax1.plot(months, data_xmr, color=BLUE, linewidth=1.8, marker='o', markersize=4, label='Active Patients')
ax1.scatter([months[i] for i in ooc1], [data_xmr[i] for i in ooc1], color=RED, zorder=5, s=60)
ax1.axhline(xbar, color=TEAL, linewidth=1.5, linestyle='--', label='CL=%.1f' % xbar)
ax1.axhline(ucl_xmr, color=ORANGE, linewidth=1.2, linestyle=':', label='UCL=%.1f' % ucl_xmr)
ax1.axhline(lcl_xmr, color=ORANGE, linewidth=1.2, linestyle=':', label='LCL=%.1f' % lcl_xmr)
ax1.set_title('IVIg Active Patient Census - XmR Chart', color=BLUE, fontsize=11, fontweight='bold')
ax1.set_xlabel('Month', fontsize=9); ax1.set_ylabel('Active Patients on IVIg', fontsize=9)
ax1.legend(fontsize=7.5, loc='upper right'); ax1.tick_params(labelsize=8)

ooc2 = [i for i in range(n_pts) if data_p[i] > ucl_p or data_p[i] < lcl_p]
ax2.plot(months, data_p, color=BLUE, linewidth=1.8, marker='o', markersize=4, label='Adherence Rate')
ax2.scatter([months[i] for i in ooc2], [data_p[i] for i in ooc2], color=RED, zorder=5, s=60)
ax2.axhline(pbar, color=TEAL, linewidth=1.5, linestyle='--', label='p-bar=%.3f' % pbar)
ax2.axhline(ucl_p, color=ORANGE, linewidth=1.2, linestyle=':', label='UCL=%.3f' % ucl_p)
ax2.axhline(lcl_p, color=ORANGE, linewidth=1.2, linestyle=':', label='LCL=%.3f' % lcl_p)
ax2.set_title('IVIg Infusion Schedule Adherence - p-Chart', color=BLUE, fontsize=11, fontweight='bold')
ax2.set_xlabel('Month', fontsize=9); ax2.set_ylabel('Proportion Adherent', fontsize=9)
ax2.legend(fontsize=7.5, loc='upper right'); ax2.tick_params(labelsize=8)

plt.tight_layout(pad=1.5)
out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chart_p1.png")
plt.savefig(out_path, dpi=150, bbox_inches='tight', facecolor=LGREY)
plt.close()
print("Saved:", out_path)
