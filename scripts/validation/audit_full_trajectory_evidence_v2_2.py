from pathlib import Path
import json

import pandas as pd


# ============================================================
# PATHS
# ============================================================

PROJECT_ROOT = Path(
    r"D:\Ecosystem_ML_Research"
)

ANNOTATION_FILE = (
    PROJECT_ROOT
    / "data"
    / "annotation"
    / "AMZN_2020_2025_full_annotation_gold_candidate_v2_2_complementarity_locus_adjudicated.xlsx"
)

OUTPUT_DIR = (
    PROJECT_ROOT
    / "results"
    / "trajectory_evidence_audit_v2_2"
)

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True,
)


# ============================================================
# CONFIGURATION
# ============================================================

EXPECTED_YEARS = [
    2020,
    2021,
    2022,
    2023,
    2024,
    2025,
]

STRATEGIC_RELEVANCE_ORDER = [
    "EVENT",
    "STATE",
    "CONTEXT",
    "IRRELEVANT",
]

MARKET_SCOPE_ORDER = [
    "CURRENT",
    "NEW",
    "AMBIGUOUS",
    "NOT_APPLICABLE",
]

COMPLEMENTARITY_LOCUS_ORDER = [
    "INTERNAL",
    "EXTERNAL",
    "MIXED",
    "AMBIGUOUS",
    "NOT_APPLICABLE",
]


# ============================================================
# LOAD FULL ANNOTATION
# ============================================================

print("=" * 78)
print("FULL TRAJECTORY EVIDENCE AUDIT")
print("=" * 78)

df = pd.read_excel(
    ANNOTATION_FILE,
    keep_default_na=False,
)

print(
    f"\nFull annotation rows loaded: "
    f"{len(df):,}"
)


# ============================================================
# HARD QA
# ============================================================

if len(df) != 1396:
    raise ValueError(
        f"Expected 1,396 full annotation rows, "
        f"found {len(df):,}."
    )


required_columns = [
    "semantic_unit_id",
    "year",
    "strategic_relevance",
    "event_type",
    "event_status",
    "market_scope",
    "complementarity_locus",
]

missing_columns = [
    column
    for column in required_columns
    if column not in df.columns
]

if missing_columns:
    raise ValueError(
        "Missing required columns:\n"
        + "\n".join(missing_columns)
    )


df["year"] = (
    df["year"]
    .astype(int)
)


observed_years = sorted(
    df["year"]
    .unique()
    .tolist()
)

if observed_years != EXPECTED_YEARS:
    raise ValueError(
        f"Unexpected years found: "
        f"{observed_years}"
    )


# ============================================================
# NORMALIZE LABELS
# ============================================================

def normalize_label(value):

    if value is None:
        return "N/A"

    value = str(value).strip()

    if value == "":
        return "N/A"

    upper_value = value.upper()

    if upper_value in {
        "NA",
        "N/A",
        "NONE",
        "NULL",
        "NAN",
    }:
        return "N/A"

    return upper_value


label_columns = [
    "strategic_relevance",
    "event_type",
    "event_status",
    "market_scope",
    "complementarity_locus",
]


for column in label_columns:

    df[column] = (
        df[column]
        .apply(normalize_label)
    )


# ============================================================
# BASIC YEAR COUNTS
# ============================================================

year_counts = (
    df["year"]
    .value_counts()
    .sort_index()
)

print(
    "\nRows by year:"
)

print(
    year_counts.to_string()
)


# ============================================================
# STRATEGIC RELEVANCE DISTRIBUTION
# ============================================================

strategic_distribution = (
    pd.crosstab(
        df["year"],
        df["strategic_relevance"],
    )
    .reindex(
        index=EXPECTED_YEARS,
        columns=STRATEGIC_RELEVANCE_ORDER,
        fill_value=0,
    )
)

strategic_distribution[
    "TOTAL"
] = strategic_distribution.sum(
    axis=1
)


print(
    "\n"
    + "=" * 78
)

print(
    "STRATEGIC RELEVANCE BY YEAR"
)

print(
    "=" * 78
)

print(
    strategic_distribution.to_string()
)


# ============================================================
# TRAJECTORY-RELEVANT EVIDENCE
# ============================================================

trajectory_df = df[
    df["strategic_relevance"]
    .isin(
        [
            "EVENT",
            "STATE",
        ]
    )
].copy()


print(
    "\n"
    + "=" * 78
)

print(
    "TRAJECTORY-RELEVANT EVIDENCE"
)

print(
    "=" * 78
)

print(
    f"\nEVENT + STATE rows: "
    f"{len(trajectory_df):,}"
)


trajectory_by_year = (
    pd.crosstab(
        trajectory_df["year"],
        trajectory_df["strategic_relevance"],
    )
    .reindex(
        index=EXPECTED_YEARS,
        columns=[
            "EVENT",
            "STATE",
        ],
        fill_value=0,
    )
)

trajectory_by_year[
    "TOTAL"
] = trajectory_by_year.sum(
    axis=1
)


print(
    "\nEVENT / STATE by year:"
)

print(
    trajectory_by_year.to_string()
)


# ============================================================
# MARKET SCOPE
# ============================================================

market_scope_distribution = (
    pd.crosstab(
        trajectory_df["year"],
        trajectory_df["market_scope"],
    )
    .reindex(
        index=EXPECTED_YEARS,
        columns=MARKET_SCOPE_ORDER,
        fill_value=0,
    )
)


print(
    "\n"
    + "=" * 78
)

print(
    "MARKET SCOPE — EVENT + STATE"
)

print(
    "=" * 78
)

print(
    market_scope_distribution.to_string()
)


market_scope_totals = (
    trajectory_df[
        "market_scope"
    ]
    .value_counts()
    .reindex(
        MARKET_SCOPE_ORDER,
        fill_value=0,
    )
)


print(
    "\nMarket scope totals:"
)

print(
    market_scope_totals.to_string()
)


# ============================================================
# COMPLEMENTARITY LOCUS
# ============================================================

locus_distribution = (
    pd.crosstab(
        trajectory_df["year"],
        trajectory_df[
            "complementarity_locus"
        ],
    )
    .reindex(
        index=EXPECTED_YEARS,
        columns=COMPLEMENTARITY_LOCUS_ORDER,
        fill_value=0,
    )
)


print(
    "\n"
    + "=" * 78
)

print(
    "COMPLEMENTARITY LOCUS — EVENT + STATE"
)

print(
    "=" * 78
)

print(
    locus_distribution.to_string()
)


locus_totals = (
    trajectory_df[
        "complementarity_locus"
    ]
    .value_counts()
    .reindex(
        COMPLEMENTARITY_LOCUS_ORDER,
        fill_value=0,
    )
)


print(
    "\nComplementarity locus totals:"
)

print(
    locus_totals.to_string()
)

# ============================================================
# HARD QA — FINAL V2.2 TRAJECTORY COUNTS
# ============================================================

if len(trajectory_df) != 305:
    raise AssertionError(
        f"Expected 305 EVENT + STATE rows, "
        f"found {len(trajectory_df):,}."
    )


expected_market_scope_totals = {
    "CURRENT": 207,
    "NEW": 0,
    "AMBIGUOUS": 11,
    "NOT_APPLICABLE": 87,
}


observed_market_scope_totals = {
    label: int(
        market_scope_totals.get(
            label,
            0,
        )
    )
    for label
    in expected_market_scope_totals
}


if (
    observed_market_scope_totals
    != expected_market_scope_totals
):
    raise AssertionError(
        "Unexpected final V2.2 market-scope totals.\n"
        f"Expected: {expected_market_scope_totals}\n"
        f"Observed: {observed_market_scope_totals}"
    )


expected_locus_totals = {
    "INTERNAL": 111,
    "EXTERNAL": 54,
    "MIXED": 80,
    "AMBIGUOUS": 13,
    "NOT_APPLICABLE": 47,
}


observed_locus_totals = {
    label: int(
        locus_totals.get(
            label,
            0,
        )
    )
    for label
    in expected_locus_totals
}


if observed_locus_totals != expected_locus_totals:
    raise AssertionError(
        "Unexpected final V2.2 complementarity-locus totals.\n"
        f"Expected: {expected_locus_totals}\n"
        f"Observed: {observed_locus_totals}"
    )


print(
    "\nFinal V2.2 hard QA: PASS"
)
# ============================================================
# EVENT TYPE
# ============================================================

event_df = trajectory_df[
    trajectory_df[
        "strategic_relevance"
    ]
    == "EVENT"
].copy()


event_type_distribution = (
    pd.crosstab(
        event_df["year"],
        event_df["event_type"],
    )
    .reindex(
        index=EXPECTED_YEARS,
        fill_value=0,
    )
)


print(
    "\n"
    + "=" * 78
)

print(
    "EVENT TYPE — EVENT ROWS ONLY"
)

print(
    "=" * 78
)

print(
    event_type_distribution.to_string()
)


# ============================================================
# EVENT STATUS
# ============================================================

event_status_distribution = (
    pd.crosstab(
        event_df["year"],
        event_df["event_status"],
    )
    .reindex(
        index=EXPECTED_YEARS,
        fill_value=0,
    )
)


print(
    "\n"
    + "=" * 78
)

print(
    "EVENT STATUS — EVENT ROWS ONLY"
)

print(
    "=" * 78
)

print(
    event_status_distribution.to_string()
)


# ============================================================
# MARKET SCOPE × COMPLEMENTARITY LOCUS
# ============================================================

scope_locus_crosstab = pd.crosstab(
    trajectory_df["market_scope"],
    trajectory_df[
        "complementarity_locus"
    ],
)


print(
    "\n"
    + "=" * 78
)

print(
    "MARKET SCOPE × COMPLEMENTARITY LOCUS"
)

print(
    "=" * 78
)

print(
    scope_locus_crosstab.to_string()
)


# ============================================================
# DERIVE THEORY QUADRANT WHERE POSSIBLE
# ============================================================

def derive_quadrant(row):

    scope = row[
        "market_scope"
    ]

    locus = row[
        "complementarity_locus"
    ]

    if (
        scope == "CURRENT"
        and locus == "INTERNAL"
    ):
        return "Q1_CURRENT_INTERNAL"

    if (
        scope == "CURRENT"
        and locus == "EXTERNAL"
    ):
        return "Q2_CURRENT_EXTERNAL"

    if (
        scope == "NEW"
        and locus == "EXTERNAL"
    ):
        return "Q3_NEW_EXTERNAL"

    if (
        scope == "NEW"
        and locus == "INTERNAL"
    ):
        return "Q4_NEW_INTERNAL"

    return "UNRESOLVED"


trajectory_df[
    "quadrant_derived"
] = trajectory_df.apply(
    derive_quadrant,
    axis=1,
)


quadrant_distribution = (
    pd.crosstab(
        trajectory_df["year"],
        trajectory_df[
            "quadrant_derived"
        ],
    )
    .reindex(
        index=EXPECTED_YEARS,
        fill_value=0,
    )
)


print(
    "\n"
    + "=" * 78
)

print(
    "DERIVED THEORY QUADRANTS"
)

print(
    "=" * 78
)

print(
    quadrant_distribution.to_string()
)


quadrant_totals = (
    trajectory_df[
        "quadrant_derived"
    ]
    .value_counts()
)


print(
    "\nQuadrant totals:"
)

print(
    quadrant_totals.to_string()
)


# ============================================================
# SPECIFIC CHECK: DOES NEW EXIST?
# ============================================================

new_scope_df = trajectory_df[
    trajectory_df[
        "market_scope"
    ]
    == "NEW"
].copy()


print(
    "\n"
    + "=" * 78
)

print(
    "CRITICAL CHECK — MARKET_SCOPE = NEW"
)

print(
    "=" * 78
)

print(
    f"\nNEW rows in full trajectory evidence: "
    f"{len(new_scope_df):,}"
)


if len(new_scope_df) > 0:

    print(
        "\nNEW rows by year:"
    )

    print(
        new_scope_df[
            "year"
        ]
        .value_counts()
        .sort_index()
        .to_string()
    )

    print(
        "\nNEW semantic unit IDs:"
    )

    for semantic_unit_id in (
        new_scope_df[
            "semantic_unit_id"
        ]
        .tolist()
    ):

        print(
            semantic_unit_id
        )

else:

    print(
        "\nNo NEW labels are present "
        "in the full EVENT + STATE corpus."
    )


# ============================================================
# FULL EVIDENCE EXPORT
# ============================================================

trajectory_export_columns = [
    "semantic_unit_id",
    "year",
    "strategic_relevance",
    "event_type",
    "event_status",
    "market_scope",
    "complementarity_locus",
    "quadrant_derived",
]

optional_columns = [
    "item_number",
    "text",
    "coder_confidence",
    "coder_note",
]

for column in optional_columns:

    if column in trajectory_df.columns:
        trajectory_export_columns.append(
            column
        )


trajectory_export_df = (
    trajectory_df[
        trajectory_export_columns
    ]
    .copy()
)


# ============================================================
# SAVE OUTPUTS
# ============================================================

STRATEGIC_FILE = (
    OUTPUT_DIR
    / "AMZN_full_strategic_relevance_by_year_v2_2.csv"
)

TRAJECTORY_FILE = (
    OUTPUT_DIR
    / "AMZN_full_event_state_by_year_v2_2.csv"
)

MARKET_SCOPE_FILE = (
    OUTPUT_DIR
    / "AMZN_full_market_scope_by_year_v2_2.csv"
)

LOCUS_FILE = (
    OUTPUT_DIR
    / "AMZN_full_complementarity_locus_by_year_v2_2.csv"
)

EVENT_TYPE_FILE = (
    OUTPUT_DIR
    / "AMZN_full_event_type_by_year_v2_2.csv"
)

EVENT_STATUS_FILE = (
    OUTPUT_DIR
    / "AMZN_full_event_status_by_year_v2_2.csv"
)

SCOPE_LOCUS_FILE = (
    OUTPUT_DIR
    / "AMZN_full_scope_locus_crosstab_v2_2.csv"
)

QUADRANT_FILE = (
    OUTPUT_DIR
    / "AMZN_full_quadrant_by_year_v2_2.csv"
)

EVIDENCE_FILE = (
    OUTPUT_DIR
    / "AMZN_full_trajectory_evidence_v2_2.csv"
)

NEW_FILE = (
    OUTPUT_DIR
    / "AMZN_full_NEW_scope_evidence_v2_2.csv"
)

SUMMARY_FILE = (
    OUTPUT_DIR
    / "AMZN_full_trajectory_evidence_audit_v2_2.json"
)


strategic_distribution.to_csv(
    STRATEGIC_FILE,
    encoding="utf-8-sig",
)

trajectory_by_year.to_csv(
    TRAJECTORY_FILE,
    encoding="utf-8-sig",
)

market_scope_distribution.to_csv(
    MARKET_SCOPE_FILE,
    encoding="utf-8-sig",
)

locus_distribution.to_csv(
    LOCUS_FILE,
    encoding="utf-8-sig",
)

event_type_distribution.to_csv(
    EVENT_TYPE_FILE,
    encoding="utf-8-sig",
)

event_status_distribution.to_csv(
    EVENT_STATUS_FILE,
    encoding="utf-8-sig",
)

scope_locus_crosstab.to_csv(
    SCOPE_LOCUS_FILE,
    encoding="utf-8-sig",
)

quadrant_distribution.to_csv(
    QUADRANT_FILE,
    encoding="utf-8-sig",
)

trajectory_export_df.to_csv(
    EVIDENCE_FILE,
    index=False,
    encoding="utf-8-sig",
)

new_scope_df.to_csv(
    NEW_FILE,
    index=False,
    encoding="utf-8-sig",
)


summary = {
    "source_file":
        ANNOTATION_FILE.name,

    "annotation_status":
        "AI-assisted Gold-Candidate V2.2 Market-Scope + Complementarity-Locus Adjudicated",

    "audit_version":
        "v2_2",

    "full_rows":
        int(
            len(df)
        ),

    "trajectory_relevant_rows":
        int(
            len(
                trajectory_df
            )
        ),

    "event_rows":
        int(
            (
                trajectory_df[
                    "strategic_relevance"
                ]
                == "EVENT"
            ).sum()
        ),

    "state_rows":
        int(
            (
                trajectory_df[
                    "strategic_relevance"
                ]
                == "STATE"
            ).sum()
        ),

    "market_scope_totals": {
        label:
            int(
                market_scope_totals.get(
                    label,
                    0
                )
            )
        for label
        in MARKET_SCOPE_ORDER
    },

    "complementarity_locus_totals": {
        label:
            int(
                locus_totals.get(
                    label,
                    0
                )
            )
        for label
        in COMPLEMENTARITY_LOCUS_ORDER
    },

    "new_market_scope_rows":
        int(
            len(
                new_scope_df
            )
        ),

    "quadrant_totals": {
        str(label):
            int(count)
        for label, count
        in quadrant_totals.items()
    },

    "methodological_note": (
        "Exact and near duplicate disclosures are intentionally "
        "retained in this trajectory audit because repeated "
        "disclosure across years may represent persistence of "
        "a strategic state. This differs from the ML dataset, "
        "where duplicates were controlled to prevent leakage."
    ),
}


with open(
    SUMMARY_FILE,
    "w",
    encoding="utf-8",
) as file:

    json.dump(
        summary,
        file,
        indent=2,
        ensure_ascii=False,
    )


# ============================================================
# SAVED FILES
# ============================================================

print(
    "\n"
    + "=" * 78
)

print(
    "SAVED OUTPUTS"
)

print(
    "=" * 78
)


for file_path in [
    STRATEGIC_FILE,
    TRAJECTORY_FILE,
    MARKET_SCOPE_FILE,
    LOCUS_FILE,
    EVENT_TYPE_FILE,
    EVENT_STATUS_FILE,
    SCOPE_LOCUS_FILE,
    QUADRANT_FILE,
    EVIDENCE_FILE,
    NEW_FILE,
    SUMMARY_FILE,
]:

    print(
        file_path
    )


print(
    "\n"
    + "=" * 78
)

print(
    "FULL TRAJECTORY EVIDENCE AUDIT COMPLETE"
)

print(
    "=" * 78
)

print(
    "\nNo model training was performed."
)

print(
    "No duplicate disclosures were removed."
)