# Experiment files

This folder contains reproducible extraction outputs, pairwise comparisons, and figures for the antipsychotic EPS analysis.

## Reproduce the database filters

From the repository root, run:

```bash
python experiment/reproduce_chembl_eps_filter.py
python experiment/reproduce_ctd_eps_filter.py
python experiment/make_pairwise_eps_plot.py
python experiment/make_string_eps_network_plot.py
python experiment/make_mental_disease_plot.py
python experiment/make_pathway_plot.py
```

The scripts use the source files in `data/` and regenerate the principal filtered ChEMBL and CTD outputs.

## Main outputs

- `chembl_eps_core_activities_full_v2.csv`: ChEMBL `Ki` and `IC50` records for the selected EPS-related target IDs.
- `ctd_human_eps_core_interactions.tsv`: human CTD chemical-gene records for the EPS-core genes.
- `ctd_antipsychotic_eps_disease_matches.tsv`: CTD rows matching movement-disorder terms.
- `eps_evidence_table.csv`: grouped evidence rows with source IDs and literature identifiers.
- `combined_eps_candidate_scores.csv`: exploratory pairwise score combining CTD gene overlap and ChEMBL target overlap.
- `eps_pairwise_shared_nodes.png` and `.pdf`: pairwise shared-node visualization.
- `string_eps_core_network.tsv`: STRING functional associations among the EPS-core proteins.
- `string_eps_core_network.png` and `.pdf`: STRING network visualization.
- `ctd_antipsychotic_mental_disease_matches.tsv`: CTD rows related to psychiatric or mental-disease terms.
- `clinpgx_antipsychotic_pgx_evidence.csv`: supporting pharmacogenomics evidence for individual response variation.
- `mental_disease_ctd_counts.png` and `.pdf`: mental-disease-related CTD record counts by drug.
- `kegg_reactome_eps_pathways.csv`: KEGG and Reactome pathway/entity mappings for EPS-core proteins.
- `pathway_context_counts.png` and `.pdf`: pathway-context visualization.

## Interpretation rule

Shared nodes identify candidates for follow-up mixture testing. They do not demonstrate synergistic toxicity and cannot distinguish synergy, additivity, or antagonism.
