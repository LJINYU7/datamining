import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('data/kegg_reactome_eps_pathways.csv')
counts = df.groupby(['database', 'gene']).size().unstack(fill_value=0)
ax = counts.plot(kind='bar', figsize=(8, 5), color=['#0072B2', '#E69F00'], width=0.75)
ax.set_xlabel('Database and EPS-core gene')
ax.set_ylabel('Mapped pathway/entity records')
ax.set_title('KEGG and Reactome context for EPS-core proteins')
ax.tick_params(axis='x', rotation=25)
ax.legend(title='Gene')
fig = ax.get_figure()
fig.text(0.01, 0.01, 'Counts summarize mapped database records; they are not pathway activity measurements.', fontsize=8)
fig.tight_layout(rect=(0, 0.05, 1, 1))
fig.savefig('experiment/pathway_context_counts.png', dpi=300)
fig.savefig('experiment/pathway_context_counts.pdf')
