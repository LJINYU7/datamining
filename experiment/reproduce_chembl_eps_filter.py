from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "experiment" / "chembl_eps_core_activities_full_v2.csv"

DRUGS = ["clozapine", "risperidone", "olanzapine", "haloperidol"]
TARGET_IDS = {
    "CHEMBL217", "CHEMBL339", "CHEMBL224", "CHEMBL322", "CHEMBL225",
    "CHEMBL324", "CHEMBL1833", "CHEMBL1907610", "CHEMBL229", "CHEMBL319",
    "CHEMBL2093870",
}

records = []
for drug in DRUGS:
    path = DATA / f"{drug}_chembl_activities.csv"
    frame = pd.read_csv(path, sep=";", dtype=str)
    frame = frame[
        frame["Standard Type"].isin(["Ki", "IC50"])
        & frame["Target ChEMBL ID"].isin(TARGET_IDS)
    ]
    for _, row in frame.iterrows():
        records.append(
            {
                "drug_name": drug,
                "molecule_chembl_id": row["Molecule ChEMBL ID"],
                "standard_type": row["Standard Type"],
                "standard_relation": row["Standard Relation"],
                "standard_value": row["Standard Value"],
                "standard_units": row["Standard Units"],
                "pchembl_value": row["pChEMBL Value"],
                "assay_id": row["Assay ChEMBL ID"],
                "assay_description": row["Assay Description"],
                "assay_organism": row["Assay Organism"],
                "target_chembl_id": row["Target ChEMBL ID"],
                "target_name": row["Target Name"],
                "target_type": row["Target Type"],
                "target_organism": row["Target Organism"],
                "document_chembl_id": row["Document ChEMBL ID"],
                "source_name": row["Source Name"],
                "document_year": row["Document Year"],
            }
        )

pd.DataFrame(records).to_csv(OUT, index=False)
print(f"Wrote {len(records)} rows to {OUT}")
