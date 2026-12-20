from pathlib import Path
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
path = root / 'data' / 'ctd_antipsychotic_mental_disease_matches.tsv'
drugs = ['Clozapine', 'Risperidone', 'Olanzapine', 'Haloperidol']
lines = path.read_text(encoding='utf-8').splitlines()
counts = [sum(line.startswith(drug + '\t') for line in lines) for drug in drugs]

fig, ax = plt.subplots(figsize=(10, 5.5), layout='constrained')
bars = ax.bar(drugs, counts, color=['#0072B2', '#E69F00', '#009E73', '#CC79A7'], width=0.65)
ax.bar_label(bars, padding=3)
ax.set_ylabel('CTD matching rows')
ax.set_title('Mental-disease-related CTD records by antipsychotic')
ax.tick_params(axis='x', labelrotation=20)
ax.text(0, -0.2, 'Counts reflect database records matching schizophrenia, bipolar, depressive, psychiatric, or mental-disorder terms; they are not patient risk estimates.',
        transform=ax.transAxes, fontsize=8, va='top')
fig.savefig(root / 'experiment' / 'mental_disease_ctd_counts.png', dpi=300)
fig.savefig(root / 'experiment' / 'mental_disease_ctd_counts.pdf')
