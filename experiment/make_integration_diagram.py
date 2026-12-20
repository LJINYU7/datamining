import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(figsize=(12, 3.4), layout='constrained')
ax.set_xlim(0, 12); ax.set_ylim(0, 3.4); ax.axis('off')
boxes = [(0.3, 'Drug\nChEMBL ID', '#DCEEFF'), (2.6, 'ChEMBL\nTarget ID', '#DCEEFF'), (4.9, 'UniProt\naccession', '#E5F5E0'), (7.2, 'Gene symbol\nDRD2 / HTR2A / HTR2C', '#E5F5E0'), (9.5, 'CTD human\ngene evidence', '#FEE8C8')]
for x, label, color in boxes:
    patch = FancyBboxPatch((x, 1.25), 1.8, 0.9, boxstyle='round,pad=0.04', facecolor=color, edgecolor='#333333', linewidth=1.2)
    ax.add_patch(patch)
    ax.text(x+0.9, 1.7, label, ha='center', va='center', fontsize=10, weight='bold')
for x in [2.1, 4.4, 6.7, 9.0]:
    ax.add_patch(FancyArrowPatch((x, 1.7), (x+0.5, 1.7), arrowstyle='-|>', mutation_scale=16, linewidth=1.5, color='#333333'))
ax.add_patch(FancyArrowPatch((8.1, 1.25), (8.1, 0.35), arrowstyle='-|>', mutation_scale=16, linewidth=1.5, color='#555555'))
ax.text(8.1, 0.08, 'Pairwise shared-node comparison', ha='center', va='top', fontsize=9)
ax.set_title('Identifier-based integration workflow', fontsize=14, weight='bold')
fig.savefig('experiment/integration_workflow.png', dpi=300)
fig.savefig('experiment/integration_workflow.pdf')
