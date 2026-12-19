"""Reproduce the evidence summaries and audit archived classifier predictions.

This starts with the frozen adjudicated annotation workbook, not raw reports.
It neither recreates the annotation decisions nor retrains the classifier.
"""
from pathlib import Path
import argparse
import json
from zipfile import ZipFile
from io import BytesIO

import pandas as pd
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix, classification_report

ROOT = Path(__file__).resolve().parents[1]
YEARS = list(range(2020, 2026))
LABELS = ["EVENT", "STATE", "CONTEXT", "IRRELEVANT"]
SCOPE = ["CURRENT", "NEW", "AMBIGUOUS", "NOT_APPLICABLE"]
LOCUS = ["INTERNAL", "EXTERNAL", "MIXED", "AMBIGUOUS", "NOT_APPLICABLE"]
EVIDENCE_COLUMNS = ["semantic_unit_id", "year", "strategic_relevance", "event_type",
                    "event_status", "market_scope", "complementarity_locus",
                    "quadrant_derived", "item_number", "text", "coder_confidence", "coder_note"]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def counts(series, levels):
    return {key: int((series == key).sum()) for key in levels}


def read_unique_member(archive, suffix):
    names = [name for name in archive.namelist() if name.endswith(suffix)]
    require(len(names) == 1, f"Expected exactly one archive member ending {suffix}")
    return archive.read(names[0])


def model_audit(root, annotation, output):
    specs = [
        ("development", "distilbert_development.zip", "weighted_distilbert_validation_predictions_v1.csv",
         "experiment_summary_v1.json", 2024, 70, "full_validation_accuracy", "full_validation_macro_f1"),
        ("final_test", "distilbert_final_2020_2024.zip", "final_test_predictions_v1.csv",
         "final_test_summary_v1.json", 2025, 79, "accuracy", "macro_f1"),
    ]
    rows, class_rows, matrices = [], [], []
    for split, filename, predictions, summary, year, n, acc_key, macro_key in specs:
        with ZipFile(root / "models" / filename) as z:
            p = pd.read_csv(BytesIO(read_unique_member(z, predictions)))
            metadata = json.loads(read_unique_member(z, summary))
            has_weights = any(name.endswith((".safetensors", "pytorch_model.bin")) for name in z.namelist())
        require(len(p) == n and set(p.year) == {year}, f"{split}: unexpected split")
        require(p.semantic_unit_id.is_unique, f"{split}: duplicate ID")
        matched = p.merge(annotation[["semantic_unit_id", "year", "text", "strategic_relevance"]],
                          on="semantic_unit_id", how="left", suffixes=("_pred", "_corpus"), validate="one_to_one")
        for field in ("year", "text", "strategic_relevance"):
            require(matched[f"{field}_pred"].eq(matched[f"{field}_corpus"]).all(),
                    f"{split}: mismatch with annotation for {field}")
        y, pred = p.strategic_relevance, p.predicted_strategic_relevance
        require(set(y).issubset(LABELS) and set(pred).issubset(LABELS), f"{split}: unknown label")
        acc = float(accuracy_score(y, pred))
        macro = float(f1_score(y, pred, labels=LABELS, average="macro", zero_division=0))
        weighted = float(f1_score(y, pred, labels=LABELS, average="weighted", zero_division=0))
        require(abs(acc-metadata[acc_key]) < 1e-6 and abs(macro-metadata[macro_key]) < 1e-6,
                f"{split}: archived metric mismatch")
        rows.append(dict(split=split, year=year, n=n, accuracy=acc, macro_f1=macro,
                         weighted_f1=weighted, incorrect=int((y != pred).sum()),
                         annotation_matches=len(matched), weights_in_archive=has_weights))
        report = classification_report(y, pred, labels=LABELS, output_dict=True, zero_division=0)
        class_rows.extend(dict(split=split, label=label, **report[label]) for label in LABELS)
        cm = confusion_matrix(y, pred, labels=LABELS)
        matrices.extend(dict(split=split, actual=label, **{f"predicted_{k}": int(v) for k,v in zip(LABELS, cm[i])})
                        for i,label in enumerate(LABELS))
    pd.DataFrame(rows).to_csv(output / "classifier_metrics.csv", index=False)
    pd.DataFrame(class_rows).to_csv(output / "classifier_per_class.csv", index=False)
    pd.DataFrame(matrices).to_csv(output / "classifier_confusion_matrices.csv", index=False)
    return rows


def run(root, output):
    output.mkdir(parents=True, exist_ok=True)
    workbook = root / "data" / "AMZN_2020_2025_annotation_final.xlsx"
    a = pd.read_excel(workbook, sheet_name="Annotation", keep_default_na=False)
    require(len(a) == 1396 and a.semantic_unit_id.is_unique, "Unexpected annotation size or duplicate ID")
    require(sorted(a.year.unique()) == YEARS, "Unexpected years")
    require(set(a.strategic_relevance) == set(LABELS), "Unexpected relevance labels")
    e = a[a.strategic_relevance.isin(["EVENT", "STATE"])].copy()
    require(len(e) == 305, "Unexpected evidence count")
    require(set(e.market_scope).issubset(SCOPE) and set(e.complementarity_locus).issubset(LOCUS),
            "Unknown scope or locus")
    scope, locus = counts(e.market_scope, SCOPE), counts(e.complementarity_locus, LOCUS)
    require(scope == dict(zip(SCOPE, [207, 0, 11, 87])), "Unexpected scope totals")
    require(locus == dict(zip(LOCUS, [111, 54, 80, 13, 47])), "Unexpected locus totals")
    require(counts(e.strategic_relevance, ["EVENT","STATE"]) == {"EVENT":88,"STATE":217}, "Unexpected relevance totals")
    # Match the original audit's strict four-cell mapping; mixed/ambiguous/N/A remain unresolved.
    e["quadrant_derived"] = [
        {("CURRENT","INTERNAL"):"Q1_CURRENT_INTERNAL", ("CURRENT","EXTERNAL"):"Q2_CURRENT_EXTERNAL",
         ("NEW","EXTERNAL"):"Q3_NEW_EXTERNAL", ("NEW","INTERNAL"):"Q4_NEW_INTERNAL"}.get((s,l),"UNRESOLVED")
        for s,l in zip(e.market_scope,e.complementarity_locus)]
    e[EVIDENCE_COLUMNS].to_csv(output / "trajectory_evidence.csv", index=False)
    year_rows = []
    for year in YEARS:
        b = e[e.year == year]
        year_rows.append({"year":year, "evidence_count":len(b), "events":int((b.strategic_relevance=="EVENT").sum()),
            "states":int((b.strategic_relevance=="STATE").sum()),
            **{f"scope_{k.lower()}":v for k,v in counts(b.market_scope,SCOPE).items()},
            **{f"locus_{k.lower()}":v for k,v in counts(b.complementarity_locus,LOCUS).items()}})
    pd.DataFrame(year_rows).to_csv(output / "firm_year_summary.csv", index=False)
    cross = pd.crosstab(e.market_scope, e.complementarity_locus).reindex(index=SCOPE,columns=LOCUS,fill_value=0)
    cross.to_csv(output / "scope_locus_crosstab.csv")
    # Repeated disclosure is a candidate for persistence, not proof of persistent strategic action.
    e["normalized_text"] = e.text.astype(str).str.strip().str.lower().str.replace(r"\s+", " ", regex=True)
    persistence = []
    for _, g in e[e.normalized_text.ne("")].groupby("normalized_text", sort=True):
        years = sorted(g.year.unique())
        if len(years) > 1:
            persistence.append({"occurrences":len(g),"year_count":len(years),
                                "years":"|".join(map(str,years)),
                                "semantic_unit_ids":"|".join(g.semantic_unit_id),
                                "representative_text":g.text.iloc[0]})
    pd.DataFrame(persistence).to_csv(output / "persistence_candidates.csv", index=False)
    markets = pd.read_excel(workbook, sheet_name="MarketScopeAdjudication")
    complements = pd.read_excel(workbook, sheet_name="ComplementarityAdjudication")
    require(len(markets)==62 and len(complements)==114, "Unexpected adjudication record sizes")
    models = model_audit(root, a, output)
    audit = {"annotation_units":len(a),"years":YEARS, "strategic_relevance_all":counts(a.strategic_relevance,LABELS),
             "trajectory_evidence":len(e),"event_state":counts(e.strategic_relevance,["EVENT","STATE"]),
             "market_scope":scope,"complementarity_locus":locus,
             "market_scope_adjudication_records":len(markets),"complementarity_adjudication_records":len(complements),
             "cross_year_exact_text_candidate_groups":len(persistence),
             "classifier_metrics_recomputed":models,
             "scope":"Frozen annotation replay and archived prediction audit; not independent annotation, training or inference validation."}
    (output / "audit.json").write_text(json.dumps(audit, indent=2)+"\n", encoding="utf-8")
    print(f"PASS: {len(a)} annotations, {len(e)} evidence units, {len(persistence)} persistence candidates; archived classifier metrics verified.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "results")
    args = parser.parse_args()
    run(ROOT, args.output)
