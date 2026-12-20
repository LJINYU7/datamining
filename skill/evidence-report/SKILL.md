---
name: evidence-report
description: Write the final English report from the repository's data and experiment files. Use when generating or auditing the antipsychotic EPS database-integration report.
---

# Evidence report instructions

## Scope

The project compares clozapine, risperidone, olanzapine, and haloperidol for extrapyramidal symptoms (EPS). The primary candidate is clozapine–risperidone; clozapine–haloperidol and risperidone–haloperidol are secondary candidates.

## Required sources

Read `data/data_dictionary.csv`, all relevant files in `data/`, and the reproducible outputs in `experiment/` before drafting. Use only claims that can be traced to a source file, database identifier, assay ID, PubMed ID, STRING score, or document ID.

## Required report sections

1. Research question and EPS endpoint.
2. Database sources and extracted records.
3. Identifier-based integration method.
4. ChEMBL target and assay findings.
5. CTD human gene and movement-disorder findings.
6. Pairwise comparison and final candidate selection.
7. Visualization and tables.
8. Limitations, failed attempts, and improvements.
9. Reproducibility instructions and source list.

## Report structure and layout

Use this order and keep each section concise:

1. **Title and abstract**: State the EPS question, the four drugs, the databases, the primary candidate, and the evidence boundary in 150 words or fewer.
2. **Research question and endpoint**: Define EPS and explain why movement-disorder terms are used as the endpoint.
3. **Data sources**: Include a compact table from `data/data_dictionary.csv` with database, file, extracted fields, and access date.
4. **Integration method**: Include a flow diagram or compact mapping table showing drug ID → ChEMBL target ID → UniProt/gene symbol → CTD/assay evidence.
5. **Results**: Place the pairwise shared-node figure and the evidence table before the explanatory text.
   Include the STRING EPS-core protein-network figure as supporting biological context.
   If `clinpgx_antipsychotic_pgx_evidence.csv` is available, include a compact individual-variation table and state that it is supporting context, not patient-specific medical advice.
   Include the KEGG/Reactome pathway-context table and `pathway_context_counts.png` when available. Distinguish pathway membership from measured pathway activation.
6. **Candidate selection**: Explain why clozapine–risperidone is the primary candidate and list the secondary candidates.
7. **Limitations and failed attempts**: Report API failures, non-discriminating disease nodes, mixed assay types, species differences, and the absence of experimental synergy validation.
   Discuss mental-disease and pharmacogenomics analyses as additional analyses, and clearly distinguish database-record counts from patient risk.
8. **Reproducibility**: Point to `experiment/README.md`, the scripts, source files, access dates, agent/model, and report-generation prompt.
9. **References**: List database pages, document IDs, PubMed IDs, and any external authoritative sources used.

Every result section should contain at least one traceable table or figure. Do not place a long narrative before the evidence display.

## DOCX output requirements

- Save the final report as a DOCX file in `report/`.
- Embed the actual figure images from `experiment/` in the DOCX; do not leave placeholders such as `[Figure: filename]`.
- Required embedded figures are `eps_pairwise_shared_nodes.png`, `string_eps_core_network.png`, and `mental_disease_ctd_counts.png`.
- Also embed `integration_workflow.png` and `pathway_context_counts.png` when available.
- Also embed `integration_workflow.png` in Section 3.3; do not use monospaced arrow text as a substitute for the workflow diagram.
- Put a concise caption directly below each embedded figure and identify the source data file.
- Before finishing, verify that the DOCX package contains the embedded images under `word/media/` and that no `[Figure:` placeholder remains in the document text.

## Evidence rules

- Separate observed database records from analyst interpretation.
- Preserve chemical IDs, ChEMBL target IDs, gene symbols, species, assay types, units, assay IDs, document IDs, and PubMed IDs when available.
- Do not merge records only because names look similar.
- Do not combine `Ki` and `IC50` as if they were the same measurement.
- Do not treat shared targets or genes as proof of synergy.
- State explicitly that the analysis prioritizes candidates for follow-up mixture testing and cannot distinguish synergy, additivity, or antagonism.
- Record negative or non-discriminating findings, including the fact that movement-disorder disease nodes did not rank the drug pairs.

## Writing rules

- Write the report in English.
- Keep the report at or below 20 pages.
- Prefer figures and compact tables over long prose.
- Put the key figure or table before its interpretation.
- Use short paragraphs and avoid unsupported causal language.
- Do not invent missing values, pathway results, clinical effects, or experimental validation.
- If a source or field is missing, write that it was unavailable.

## Reproducibility

Use `experiment/README.md` and the scripts in `experiment/` to explain how filtered outputs and figures are regenerated. Report the database access date from `data/data_dictionary.csv`. Record the model/agent and prompt used to generate the report.

## Report-generation request

After reading this skill, write a concise English report of no more than 20 pages and save it as a DOCX file in `report/`, titled:

**Database Integration to Prioritize Antipsychotic Drug Pairs for EPS-Related Mixture Testing**

Read `data/data_dictionary.csv`, the relevant files in `data/`, and the relevant outputs in `experiment/`. Include the EPS endpoint definition, data-source table, identifier-based integration diagram or table, pairwise shared-node figure, evidence table, primary and secondary candidates, the non-discriminating movement-disorder disease-node result, failed API attempts, improvements, reproducibility instructions, and traceable references.

Use clozapine–risperidone as the primary candidate and clozapine–haloperidol plus risperidone–haloperidol as secondary candidates unless the repository evidence clearly changes this ranking. State that the result prioritizes follow-up testing and does not prove synergy. Do not add claims that cannot be traced to repository files or listed sources. If an analysis is unavailable, report the limitation instead of speculating.
