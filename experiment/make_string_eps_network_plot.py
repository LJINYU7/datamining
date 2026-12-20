import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('data/string_eps_core_network.tsv', sep='\t')
nodes = sorted(set(df['preferredName_A']) | set(df['preferredName_B']))
pos = {'DRD2': (0, 0), 'HTR2A': (1, 1), 'HTR2C': (2, 0)}

fig, ax = plt.subplots(figsize=(6, 4.5), layout='constrained')
for _, row in df.iterrows():
    x1, y1 = pos[row['preferredName_A']]
    x2, y2 = pos[row['preferredName_B']]
    ax.plot([x1, x2], [y1, y2], color='#777777', linewidth=1 + 3 * row['score'], alpha=0.75)
    ax.text((x1+x2)/2, (y1+y2)/2, f"{row['score']:.3f}", fontsize=8, color='#444444')
for node, (x, y) in pos.items():
    ax.scatter(x, y, s=1200, color='#0072B2', edgecolor='black', zorder=3)
    ax.text(x, y, node, ha='center', va='center', color='white', weight='bold', zorder=4)
ax.set_title('STRING functional associations among EPS-core proteins')
ax.set_xlim(-0.5, 2.5); ax.set_ylim(-0.45, 1.45)
ax.axis('off')
ax.text(0, -0.12, 'Edge labels are STRING combined scores; this network is supporting context, not proof of drug synergy.',
        transform=ax.transAxes, fontsize=8, va='top')
fig.savefig('experiment/string_eps_core_network.png', dpi=300)
fig.savefig('experiment/string_eps_core_network.pdf')
