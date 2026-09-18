from pathlib import Path
import csv
import json


# =============================================================================
# PATHS
# =============================================================================

PROJECT_ROOT = Path(
    r"D:\Ecosystem_ML_Research"
)

FILES = {

    "annotation":
        PROJECT_ROOT
        / "data"
        / "annotation"
        / "AMZN_2020_2025_full_annotation_gold_candidate_v2_2_complementarity_locus_adjudicated.xlsx",

    "trajectory_evidence":
        PROJECT_ROOT
        / "results"
        / "trajectory_evidence_audit_v2_2"
        / "AMZN_full_trajectory_evidence_v2_2.csv",

    "firm_year_synthesis":
        PROJECT_ROOT
        / "results"
        / "final_firm_year_synthesis_v1"
        / "AMZN_final_firm_year_synthesis_record_v1.csv",

    "trajectory_reconstruction":
        PROJECT_ROOT
        / "results"
        / "longitudinal_trajectory_reconstruction_v1"
        / "AMZN_longitudinal_trajectory_reconstruction_v1.csv",

    "trajectory_manifest":
        PROJECT_ROOT
        / "results"
        / "longitudinal_trajectory_reconstruction_v1"
        / "AMZN_longitudinal_trajectory_manifest_v1.json",
}


OUTPUT_DIR = (
    PROJECT_ROOT
    / "results"
    / "final_validation_package_v1"
)

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True,
)


VALIDATION_JSON = (
    OUTPUT_DIR
    / "AMZN_final_validation_report_v1.json"
)


# =============================================================================
# VALIDATION
# =============================================================================

print("=" * 78)
print("FINAL VALIDATION PACKAGE")
print("=" * 78)


results = {}


# -----------------------------------------------------------------------------
# FILE EXISTENCE
# -----------------------------------------------------------------------------

for name, path in FILES.items():

    exists = path.exists()

    results[f"{name}_exists"] = exists

    print(
        f"{name}:",
        "FOUND" if exists else "MISSING"
    )

    if not exists:

        raise FileNotFoundError(
            f"Missing required file:\n{path}"
        )


# -----------------------------------------------------------------------------
# TRAJECTORY EVIDENCE QA
# -----------------------------------------------------------------------------

with FILES["trajectory_evidence"].open(
    "r",
    encoding="utf-8-sig",
    newline=""
) as file:

    trajectory_rows = list(
        csv.DictReader(file)
    )


results["trajectory_rows"] = len(
    trajectory_rows
)

print(
    "\nTrajectory evidence rows:",
    len(trajectory_rows)
)


if len(trajectory_rows) != 305:

    raise AssertionError(
        "Trajectory evidence row count mismatch."
    )


years = sorted(
    {
        int(
            row["year"]
        )
        for row
        in trajectory_rows
    }
)


results["trajectory_years"] = years

print(
    "Trajectory years:",
    years
)


if years != [
    2020,
    2021,
    2022,
    2023,
    2024,
    2025,
]:

    raise AssertionError(
        "Unexpected trajectory years."
    )


# -----------------------------------------------------------------------------
# FIRM-YEAR SYNTHESIS QA
# -----------------------------------------------------------------------------

with FILES["firm_year_synthesis"].open(
    "r",
    encoding="utf-8-sig",
    newline=""
) as file:

    synthesis_rows = list(
        csv.DictReader(file)
    )


results["firm_year_records"] = len(
    synthesis_rows
)

print(
    "Firm-year synthesis records:",
    len(synthesis_rows)
)


if len(synthesis_rows) != 6:

    raise AssertionError(
        "Expected six firm-year synthesis records."
    )


# -----------------------------------------------------------------------------
# LONGITUDINAL RECONSTRUCTION QA
# -----------------------------------------------------------------------------

with FILES["trajectory_reconstruction"].open(
    "r",
    encoding="utf-8-sig",
    newline=""
) as file:

    reconstruction_rows = list(
        csv.DictReader(file)
    )


results["trajectory_reconstruction_records"] = len(
    reconstruction_rows
)

print(
    "Trajectory reconstruction records:",
    len(reconstruction_rows)
)


if len(reconstruction_rows) != 6:

    raise AssertionError(
        "Expected six trajectory reconstruction records."
    )


# -----------------------------------------------------------------------------
# FINAL TRAJECTORY CLASS
# -----------------------------------------------------------------------------

with FILES["trajectory_manifest"].open(
    "r",
    encoding="utf-8"
) as file:

    manifest = json.load(file)


trajectory_class = manifest.get(
    "trajectory_class",
    ""
)


results["final_trajectory_class"] = trajectory_class


print(
    "\nFinal trajectory:"
)

print(
    trajectory_class
)


if not trajectory_class:

    raise AssertionError(
        "Missing final trajectory classification."
    )


# -----------------------------------------------------------------------------
# SAVE REPORT
# -----------------------------------------------------------------------------

results["validation_status"] = "PASS"

with VALIDATION_JSON.open(
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        results,
        file,
        ensure_ascii=False,
        indent=2,
    )


# =============================================================================
# REPORT
# =============================================================================

print(
    "\n"
    + "=" * 78
)

print(
    "FINAL VALIDATION COMPLETE"
)

print(
    "=" * 78
)

print(
    "\nSaved:"
)

print(
    VALIDATION_JSON
)

print(
    "\nSTATUS: PASS"
)