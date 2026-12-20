import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('experiment/combined_eps_candidate_scores.csv')
df['pair'] = df['drug_a'].str.title() + '–' + df['drug_b'].str.title()
df = df.sort_values('combined_candidate_score', ascending=True)

fig, ax = plt.subplots(figsize=(8, 4.8), layout='constrained')
y = range(len(df))
ax.barh(y, df['ctd_common_eps_genes'], label='CTD shared human EPS genes', color='#0072B2')
ax.barh(y, df['chembl_common_core_targets'], left=df['ctd_common_eps_genes'],
        label='ChEMBL shared core targets', color='#E69F00')
ax.set_yticks(list(y), df['pair'])
ax.set_xlabel('Count of shared nodes (unweighted exploratory score)')
ax.set_title('Shared EPS-related nodes across antipsychotic drug pairs')
ax.legend(frameon=False)
ax.text(0, -0.22, 'CTD: human EPS-core genes; ChEMBL: selected dopamine/serotonin/alpha-1 target IDs.\nCounts are exploratory and do not demonstrate synergistic toxicity.',
        transform=ax.transAxes, fontsize=8, va='top')
fig.savefig('experiment/eps_pairwise_shared_nodes.png', dpi=300)
fig.savefig('experiment/eps_pairwise_shared_nodes.pdf')
