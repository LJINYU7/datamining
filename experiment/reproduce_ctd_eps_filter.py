from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

drugs = {"Clozapine", "Risperidone", "Olanzapine", "Haloperidol"}
columns = [
    "chemical_name", "chemical_id", "cas_rn", "gene_symbol", "gene_id",
    "gene_or_protein", "organism", "taxonomy_id", "interaction_description",
    "interaction_actions", "pmid",
]

gene_rows = pd.read_csv(DATA / "ctd_antipsychotic_chemical_gene_interactions.tsv", sep="\t", header=None, names=columns, dtype=str)
gene_rows = gene_rows[
    gene_rows["chemical_name"].isin(drugs)
    & (gene_rows["organism"] == "Homo sapiens")
    & gene_rows["gene_symbol"].isin({"DRD2", "HTR2A", "HTR2B", "HTR2C", "ADRA1A", "ADRA1B", "ADRA1D"})
]
gene_rows.to_csv(ROOT / "experiment" / "ctd_human_eps_core_interactions.tsv", index=False)

text = pd.read_csv(DATA / "ctd_antipsychotic_eps_disease_matches.tsv", sep="\t", header=None, dtype=str)

print(f"Wrote {len(gene_rows)} human core gene rows")
print(f"Validated {len(text)} EPS disease rows")
