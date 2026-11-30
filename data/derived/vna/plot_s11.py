"""Plot the digitised S11 curve. Usage: python plot_s11.py outdir"""
import sys, csv
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
d = sys.argv[1]
r = list(csv.DictReader(open(d+'/2026-11-25_gp868_S11_digitised.csv')))
f = np.array([float(x['f_MHz']) for x in r]); s = np.array([float(x['S11_dB']) for x in r])
INK, INK2, GRID, BLUE, BG = '#0b0b0b', '#52514e', '#e4e3df', '#2a78d6', '#fcfcfb'
plt.rcParams.update({'font.family':'sans-serif','font.sans-serif':['Helvetica','Arial','DejaVu Sans'],'font.size':10,'svg.fonttype':'path'})
fig, ax = plt.subplots(figsize=(7, 4.1), facecolor=BG); ax.set_facecolor(BG)
ax.axvspan(f[s <= -10].min(), f[s <= -10].max(), color=BLUE, alpha=.08, lw=0)
ax.axhline(-10, color=INK2, lw=1)
ax.plot(f, s, color=BLUE, lw=2, solid_joinstyle='round', solid_capstyle='round')
ax.plot([868.286], [-17.6], 'o', ms=8, color=BLUE, mec=BG, mew=1.5, zorder=5)
i = s.argmin(); ax.plot([f[i]], [s[i]], 'o', ms=8, color=BLUE, mec=BG, mew=1.5, zorder=5)
ax.annotate('868.3 MHz: −17.6 dB', (868.286, -17.6), (-10, -3), textcoords='offset points', ha='right', color=INK)
ax.annotate(f'minimum ≈ {f[i]:.0f} MHz, ≈ {s[i]:.0f} dB'.replace('-', '−'), (f[i], s[i]), (12, -4), textcoords='offset points', ha='left', color=INK)
ax.text(622, -10.4, '−10 dB', color=INK2, va='top')
ax.text(905, -1.0, f'below −10 dB: ≈ {f[s<=-10].min():.0f}–{f[s<=-10].max():.0f} MHz', color=INK2, ha='center', va='top')
ax.set(xlim=(618, 1118), ylim=(-40, 0), xlabel='Frequency (MHz)', ylabel='S11 (dB)')
ax.set_xticks(range(650, 1101, 50)); ax.set_yticks(range(-40, 1, 10)); ax.set_yticklabels([str(t).replace('-', '−') for t in range(-40, 1, 10)])
ax.grid(color=GRID, lw=.8); ax.set_axisbelow(True); ax.tick_params(colors=INK2, length=0)
ax.xaxis.label.set_color(INK2); ax.yaxis.label.set_color(INK2)
for k in ax.spines: ax.spines[k].set_visible(False)
ax.set_title('868 MHz ground-plane antenna, final radiator: S11, 25 Nov 2026', loc='left', color=INK, fontsize=12, pad=10)
fig.text(.012, .012, 'Digitised from R&S FSH8 display (500 MHz span, RBW 10 kHz); display showed (fcal?). Measured through a short cable.', color=INK2, fontsize=8)
fig.tight_layout(rect=(0, .04, 1, 1))
for e in ('png', 'svg'): fig.savefig(f'{d}/2026-11-25_gp868_S11.{e}', dpi=200, facecolor=BG)
