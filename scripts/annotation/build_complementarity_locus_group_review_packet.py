from pathlib import Path

import pandas as pd


# =============================================================================
# PATHS
# =============================================================================

PROJECT_ROOT = Path(
    r"D:\Ecosystem_ML_Research"
)

SOURCE_FILE = (
    PROJECT_ROOT
    / "results"
    / "complementarity_locus_validity_audit_v2"
    / "AMZN_complementarity_locus_unique_text_review_groups_v2.csv"
)

OUTPUT_DIR = (
    PROJECT_ROOT
    / "results"
    / "complementarity_locus_group_review"
)

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

OUTPUT_FILE = (
    OUTPUT_DIR
    / "AMZN_complementarity_locus_group_review_packet_v1.csv"
)


# =============================================================================
# LOAD
# =============================================================================

print("=" * 78)
print("BUILD COMPLEMENTARITY LOCUS GROUP REVIEW PACKET")
print("=" * 78)

if not SOURCE_FILE.exists():
    raise FileNotFoundError(
        f"Source file not found:\n{SOURCE_FILE}"
    )

df = pd.read_csv(
    SOURCE_FILE,
    keep_default_na=False,
)

print(
    f"\nSource review groups loaded: "
    f"{len(df):,}"
)


# =============================================================================
# HARD QA
# =============================================================================

if len(df) != 57:
    raise AssertionError(
        f"Expected 57 review groups, "
        f"found {len(df):,}."
    )

required_columns = {
    "review_id",
    "occurrence_count",
    "first_year",
    "last_year",
    "years",
    "semantic_unit_ids",
    "current_locus_labels",
    "event_types",
    "mandatory_review",
    "maximum_review_score",
    "maximum_priority",
    "review_reasons",
    "text",
}

missing_columns = (
    required_columns
    - set(df.columns)
)

if missing_columns:
    raise AssertionError(
        "Missing required columns:\n"
        + "\n".join(
            sorted(missing_columns)
        )
    )

if df["review_id"].duplicated().any():
    raise AssertionError(
        "Duplicate review_id values found."
    )


# =============================================================================
# HUMAN-REVIEW FIELDS
#
# GROUP REVIEW IS TRIAGE ONLY.
# FINAL DECISIONS MUST BE MADE AT OCCURRENCE LEVEL.
# =============================================================================

df["group_review_action"] = ""

df["provisional_locus_assessment"] = ""

df["architectural_role_summary"] = ""

df["internal_complement_evidence"] = ""

df["external_complement_evidence"] = ""

df["mixed_materiality_assessment"] = ""

df["complement_relevance_assessment"] = ""

df["needs_occurrence_level_review"] = ""

df["group_review_note"] = ""


# =============================================================================
# REVIEW GUIDANCE
# =============================================================================

df["review_guidance"] = (
    "Group-level review is triage only. Determine whether the text "
    "contains a meaningful value-creating complement relationship. "
    "INTERNAL requires the key complement to be primarily owned, "
    "controlled, developed, or operated by Amazon. EXTERNAL requires "
    "the key complement to be supplied by an independent ecosystem "
    "actor. MIXED requires both internal and external complements to "
    "be materially relevant to the same strategic configuration. "
    "Do not treat every supplier, employee, contractor, customer, "
    "vendor, or third party as a complement. If architectural meaning "
    "changes by year or occurrence, mark the group for occurrence-level "
    "review rather than forcing one group-level decision."
)


# =============================================================================
# REORDER
# =============================================================================

front_columns = [
    "review_id",
    "occurrence_count",
    "first_year",
    "last_year",
    "years",
    "current_locus_labels",
    "event_types",
    "mandatory_review",
    "maximum_review_score",
    "maximum_priority",
    "review_reasons",
    "text",
    "group_review_action",
    "provisional_locus_assessment",
    "architectural_role_summary",
    "internal_complement_evidence",
    "external_complement_evidence",
    "mixed_materiality_assessment",
    "complement_relevance_assessment",
    "needs_occurrence_level_review",
    "group_review_note",
    "review_guidance",
    "semantic_unit_ids",
]

remaining_columns = [
    column
    for column in df.columns
    if column not in front_columns
]

df = df[
    front_columns
    + remaining_columns
]


# =============================================================================
# SAVE
# =============================================================================

df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig",
)


# =============================================================================
# REPORT
# =============================================================================

print(
    f"\nReview groups written: "
    f"{len(df):,}"
)

print(
    "\nCurrent locus combinations:"
)

print(
    df[
        "current_locus_labels"
    ]
    .value_counts()
    .to_string()
)

print(
    "\nOccurrence-count distribution:"
)

print(
    df[
        "occurrence_count"
    ]
    .value_counts()
    .sort_index()
    .to_string()
)

print(
    "\n"
    + "=" * 78
)

print(
    "SAVED OUTPUT"
)

print(
    "=" * 78
)

print(
    OUTPUT_FILE
)

print(
    "\n"
    + "=" * 78
)

print(
    "GROUP REVIEW PACKET BUILD COMPLETE"
)

print(
    "=" * 78
)

print(
    "\nNo annotation labels were modified."
)

print(
    "Group-level decisions are provisional triage only."
)