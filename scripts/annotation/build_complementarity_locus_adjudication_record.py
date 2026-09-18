from pathlib import Path
import json

import pandas as pd


# =============================================================================
# PATHS
# =============================================================================

PROJECT_ROOT = Path(
    r"D:\Ecosystem_ML_Research"
)

REVIEW_FILE = (
    PROJECT_ROOT
    / "results"
    / "complementarity_locus_validity_audit_v2"
    / "AMZN_complementarity_locus_manual_review_candidates_v2.csv"
)

FULL_EVENT_STATE_FILE = (
    PROJECT_ROOT
    / "results"
    / "complementarity_locus_validity_audit_v2"
    / "AMZN_complementarity_locus_all_event_state_audit_v2.csv"
)

OUTPUT_DIR = (
    PROJECT_ROOT
    / "results"
    / "complementarity_locus_adjudication"
)

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True,
)


RECORD_FILE = (
    OUTPUT_DIR
    / "AMZN_complementarity_locus_adjudication_record_v1.csv"
)

CHANGED_FILE = (
    OUTPUT_DIR
    / "AMZN_complementarity_locus_changed_occurrences_v1.csv"
)

SUMMARY_FILE = (
    OUTPUT_DIR
    / "AMZN_complementarity_locus_adjudication_summary_v1.json"
)


# =============================================================================
# CONFIGURATION
# =============================================================================

VALID_LOCUS_LABELS = {
    "INTERNAL",
    "EXTERNAL",
    "MIXED",
    "AMBIGUOUS",
    "NOT_APPLICABLE",
}


EXPECTED_REVIEW_COUNTS = {
    "MIXED": 66,
    "AMBIGUOUS": 31,
    "NOT_APPLICABLE": 8,
    "EXTERNAL": 6,
    "INTERNAL": 3,
}


EXPECTED_FULL_COUNTS_BEFORE = {
    "INTERNAL": 99,
    "EXTERNAL": 59,
    "MIXED": 66,
    "AMBIGUOUS": 31,
    "NOT_APPLICABLE": 50,
}


EXPECTED_FULL_COUNTS_AFTER = {
    "INTERNAL": 111,
    "EXTERNAL": 54,
    "MIXED": 80,
    "AMBIGUOUS": 13,
    "NOT_APPLICABLE": 47,
}


ADJUDICATION_STATUS = (
    "AI_ASSISTED_MANUAL_COMPLEMENTARITY_LOCUS_ADJUDICATED_V1"
)


# =============================================================================
# FINAL OCCURRENCE-LEVEL CHANGE MAP
#
# Groups not listed here are KEEP.
# =============================================================================

CHANGE_TARGETS = {

    # -------------------------------------------------------------------------
    # AMBIGUOUS -> INTERNAL
    # -------------------------------------------------------------------------

    "CLR2_002": "INTERNAL",
    "CLR2_010": "INTERNAL",
    "CLR2_043": "INTERNAL",
    "CLR2_045": "INTERNAL",

    # -------------------------------------------------------------------------
    # AMBIGUOUS -> MIXED
    # -------------------------------------------------------------------------

    "CLR2_006": "MIXED",
    "CLR2_026": "MIXED",

    # -------------------------------------------------------------------------
    # MIXED -> NOT_APPLICABLE
    # -------------------------------------------------------------------------

    "CLR2_019": "NOT_APPLICABLE",

    # -------------------------------------------------------------------------
    # NOT_APPLICABLE -> MIXED
    # -------------------------------------------------------------------------

    "CLR2_047": "MIXED",
    "CLR2_048": "MIXED",
    "CLR2_049": "MIXED",
    "CLR2_050": "MIXED",
    "CLR2_051": "MIXED",
    "CLR2_052": "MIXED",
    "CLR2_053": "MIXED",
    "CLR2_054": "MIXED",

    # -------------------------------------------------------------------------
    # EXTERNAL -> MIXED
    # -------------------------------------------------------------------------

    "CLR2_055": "MIXED",
    "CLR2_056": "MIXED",
}


# =============================================================================
# EXPECTED ORIGINAL LABEL FOR EVERY CHANGED GROUP
#
# This protects against accidentally applying decisions to a changed source file.
# =============================================================================

EXPECTED_ORIGINAL_LABELS = {

    "CLR2_002": "AMBIGUOUS",
    "CLR2_010": "AMBIGUOUS",
    "CLR2_043": "AMBIGUOUS",
    "CLR2_045": "AMBIGUOUS",

    "CLR2_006": "AMBIGUOUS",
    "CLR2_026": "AMBIGUOUS",

    "CLR2_019": "MIXED",

    "CLR2_047": "NOT_APPLICABLE",
    "CLR2_048": "NOT_APPLICABLE",
    "CLR2_049": "NOT_APPLICABLE",
    "CLR2_050": "NOT_APPLICABLE",
    "CLR2_051": "NOT_APPLICABLE",
    "CLR2_052": "NOT_APPLICABLE",
    "CLR2_053": "NOT_APPLICABLE",
    "CLR2_054": "NOT_APPLICABLE",

    "CLR2_055": "EXTERNAL",
    "CLR2_056": "EXTERNAL",
}


# =============================================================================
# ADJUDICATION RATIONALES
# =============================================================================

RATIONALES = {

    "CLR2_002": (
        "The focal strategic evidence concerns Amazon-controlled investments "
        "and capabilities used to improve customer experience, including "
        "capital expenditures, operating improvements, original content, "
        "service offerings, and delivery performance. No materially independent "
        "external complement is required by the focal proposition."
    ),

    "CLR2_010": (
        "The expansion is operationalized primarily through Amazon-controlled "
        "global operations, infrastructure, systems, management resources, "
        "and internally organized capabilities. The focal architectural locus "
        "is therefore INTERNAL."
    ),

    "CLR2_043": (
        "The focal strategic evidence concerns Amazon-controlled investments "
        "and operating capabilities used to improve customer experience. "
        "The passage does not identify a materially independent external "
        "complement in the focal activity."
    ),

    "CLR2_045": (
        "The passage describes continued expansion through scaling Amazon's "
        "infrastructure, including technology infrastructure, and adopting "
        "artificial intelligence and machine-learning technologies within "
        "Amazon's operations. The focal capability is primarily internally "
        "controlled."
    ),

    "CLR2_006": (
        "The focal inventory and fulfillment configuration materially combines "
        "Amazon's own sales and inventory-management activity with third-party "
        "sellers and third-party fulfillment providers. Internal and external "
        "elements participate in the same operating configuration."
    ),

    "CLR2_026": (
        "The focal inventory and fulfillment configuration materially combines "
        "Amazon-controlled inventory and operational capabilities with "
        "third-party sellers, suppliers, and third-party fulfillment providers "
        "within the same activity. MIXED is therefore more precise than "
        "AMBIGUOUS."
    ),

    "CLR2_019": (
        "The statement only identifies broad product and service sales as the "
        "primary source of revenue. It does not identify a strategically "
        "meaningful complement, capability, or architectural relationship. "
        "Complementarity locus therefore cannot be meaningfully coded."
    ),

    "CLR2_047": (
        "The sales configuration combines material participation by third-party "
        "sellers with Amazon-controlled value-creation activities including "
        "price, selection, convenience, and shipping offers. Both loci are "
        "material to the same sales configuration."
    ),

    "CLR2_048": (
        "The sales configuration combines material participation by third-party "
        "sellers with Amazon-controlled value-creation activities including "
        "price, selection, convenience, and shipping offers. Both loci are "
        "material to the same sales configuration."
    ),

    "CLR2_049": (
        "The sales configuration combines material participation by third-party "
        "sellers with Amazon-controlled value-creation activities including "
        "price, selection, convenience, and shipping offers. Both loci are "
        "material to the same sales configuration."
    ),

    "CLR2_050": (
        "The sales configuration combines material participation by third-party "
        "sellers with Amazon-controlled value-creation activities including "
        "price, selection, convenience, and shipping offers. Both loci are "
        "material to the same sales configuration."
    ),

    "CLR2_051": (
        "The sales configuration combines material participation by third-party "
        "sellers with Amazon-controlled value-creation activities including "
        "price, selection, convenience, and fast-shipping offers. Both loci are "
        "material to the same sales configuration."
    ),

    "CLR2_052": (
        "The sales configuration combines material participation by third-party "
        "sellers with Amazon-controlled value-creation activities including "
        "price, selection, convenience, and fast-shipping offers. Both loci are "
        "material to the same sales configuration."
    ),

    "CLR2_053": (
        "The sales configuration combines material participation by third-party "
        "sellers with Amazon-controlled value-creation activities including "
        "price, selection, convenience, and fast-shipping offers. Both loci are "
        "material to the same sales configuration."
    ),

    "CLR2_054": (
        "The sales configuration combines material participation by third-party "
        "sellers with Amazon-controlled value-creation activities including "
        "price, selection, convenience, and fast-shipping offers. Both loci are "
        "material to the same sales configuration."
    ),

    "CLR2_055": (
        "The focal fulfillment activity combines Amazon's fulfillment network "
        "and inventory-handling capability with inventory and demand originating "
        "from independent businesses. Both internal and external components are "
        "material to the same fulfillment configuration."
    ),

    "CLR2_056": (
        "The focal fulfillment activity combines Amazon's fulfillment network "
        "and inventory-handling capability with external sellers and other "
        "businesses whose inventory and demand are handled by Amazon. Both "
        "internal and external components are material to the same activity."
    ),
}


# =============================================================================
# HELPERS
# =============================================================================

def normalize_label(value):

    if value is None:
        return ""

    value = str(value).strip()

    if value == "":
        return ""

    return value.upper()


def derive_quadrant(
    market_scope,
    complementarity_locus,
):

    market_scope = normalize_label(
        market_scope
    )

    complementarity_locus = normalize_label(
        complementarity_locus
    )

    if (
        market_scope == "NOT_APPLICABLE"
        or complementarity_locus == "NOT_APPLICABLE"
    ):
        return "NOT_APPLICABLE"

    if (
        market_scope == "AMBIGUOUS"
        or complementarity_locus == "AMBIGUOUS"
    ):
        return "AMBIGUOUS"

    if complementarity_locus == "MIXED":
        return "MIXED"

    if (
        market_scope == "CURRENT"
        and complementarity_locus == "INTERNAL"
    ):
        return "Q1"

    if (
        market_scope == "CURRENT"
        and complementarity_locus == "EXTERNAL"
    ):
        return "Q2"

    if (
        market_scope == "NEW"
        and complementarity_locus == "EXTERNAL"
    ):
        return "Q3"

    if (
        market_scope == "NEW"
        and complementarity_locus == "INTERNAL"
    ):
        return "Q4"

    return "AMBIGUOUS"


def counts_as_dict(
    series,
    labels,
):

    counts = (
        series
        .value_counts()
    )

    return {
        label: int(
            counts.get(
                label,
                0,
            )
        )
        for label in labels
    }


# =============================================================================
# LOAD
# =============================================================================

print("=" * 78)
print("BUILD COMPLEMENTARITY LOCUS ADJUDICATION RECORD")
print("=" * 78)


if not REVIEW_FILE.exists():

    raise FileNotFoundError(
        f"Review file not found:\n"
        f"{REVIEW_FILE}"
    )


if not FULL_EVENT_STATE_FILE.exists():

    raise FileNotFoundError(
        f"Full EVENT + STATE audit file not found:\n"
        f"{FULL_EVENT_STATE_FILE}"
    )


review_df = pd.read_csv(
    REVIEW_FILE,
    keep_default_na=False,
)


full_df = pd.read_csv(
    FULL_EVENT_STATE_FILE,
    keep_default_na=False,
)


print(
    f"\nReview occurrences loaded: "
    f"{len(review_df):,}"
)

print(
    f"Full EVENT + STATE rows loaded: "
    f"{len(full_df):,}"
)


# =============================================================================
# HARD QA — SOURCE STRUCTURE
# =============================================================================

if len(review_df) != 114:

    raise AssertionError(
        f"Expected 114 review occurrences, "
        f"found {len(review_df):,}."
    )


if len(full_df) != 305:

    raise AssertionError(
        f"Expected 305 full EVENT + STATE rows, "
        f"found {len(full_df):,}."
    )


required_review_columns = {
    "review_id",
    "semantic_unit_id",
    "year",
    "strategic_relevance",
    "event_type",
    "event_status",
    "market_scope",
    "complementarity_locus",
    "quadrant_derived",
    "text",
    "codebook_version",
    "baseline_version",
    "annotation_round",
    "adjudication_status",
    "source_file",
}


missing_review_columns = (
    required_review_columns
    - set(review_df.columns)
)


if missing_review_columns:

    raise AssertionError(
        "Missing required review columns:\n"
        + "\n".join(
            sorted(
                missing_review_columns
            )
        )
    )


required_full_columns = {
    "semantic_unit_id",
    "market_scope",
    "complementarity_locus",
}


missing_full_columns = (
    required_full_columns
    - set(full_df.columns)
)


if missing_full_columns:

    raise AssertionError(
        "Missing required full-audit columns:\n"
        + "\n".join(
            sorted(
                missing_full_columns
            )
        )
    )


if review_df[
    "semantic_unit_id"
].duplicated().any():

    raise AssertionError(
        "Duplicate semantic_unit_id values "
        "found in review file."
    )


if full_df[
    "semantic_unit_id"
].duplicated().any():

    raise AssertionError(
        "Duplicate semantic_unit_id values "
        "found in full EVENT + STATE file."
    )


review_group_count = (
    review_df[
        "review_id"
    ]
    .nunique()
)


if review_group_count != 57:

    raise AssertionError(
        f"Expected 57 review groups, "
        f"found {review_group_count:,}."
    )


# =============================================================================
# NORMALIZE
# =============================================================================

for column in [
    "strategic_relevance",
    "event_type",
    "event_status",
    "market_scope",
    "complementarity_locus",
]:

    review_df[column] = (
        review_df[column]
        .apply(
            normalize_label
        )
    )


for column in [
    "market_scope",
    "complementarity_locus",
]:

    full_df[column] = (
        full_df[column]
        .apply(
            normalize_label
        )
    )


# =============================================================================
# HARD QA — VALID LOCUS LABELS
# =============================================================================

unexpected_review_labels = (
    set(
        review_df[
            "complementarity_locus"
        ].unique()
    )
    - VALID_LOCUS_LABELS
)


if unexpected_review_labels:

    raise AssertionError(
        "Unexpected review locus labels:\n"
        + "\n".join(
            sorted(
                unexpected_review_labels
            )
        )
    )


unexpected_full_labels = (
    set(
        full_df[
            "complementarity_locus"
        ].unique()
    )
    - VALID_LOCUS_LABELS
)


if unexpected_full_labels:

    raise AssertionError(
        "Unexpected full-audit locus labels:\n"
        + "\n".join(
            sorted(
                unexpected_full_labels
            )
        )
    )


# =============================================================================
# HARD QA — REVIEW COUNTS
# =============================================================================

observed_review_counts = counts_as_dict(
    review_df[
        "complementarity_locus"
    ],
    EXPECTED_REVIEW_COUNTS.keys(),
)


if observed_review_counts != EXPECTED_REVIEW_COUNTS:

    raise AssertionError(
        "Unexpected review-file locus distribution.\n"
        f"Expected: {EXPECTED_REVIEW_COUNTS}\n"
        f"Observed: {observed_review_counts}"
    )


observed_full_counts_before = counts_as_dict(
    full_df[
        "complementarity_locus"
    ],
    EXPECTED_FULL_COUNTS_BEFORE.keys(),
)


if (
    observed_full_counts_before
    != EXPECTED_FULL_COUNTS_BEFORE
):

    raise AssertionError(
        "Unexpected full EVENT + STATE locus distribution.\n"
        f"Expected: {EXPECTED_FULL_COUNTS_BEFORE}\n"
        f"Observed: {observed_full_counts_before}"
    )


# =============================================================================
# HARD QA — REVIEW IDS AND CHANGE MAP
# =============================================================================

observed_review_ids = set(
    review_df[
        "review_id"
    ].unique()
)


missing_change_groups = (
    set(
        CHANGE_TARGETS
    )
    - observed_review_ids
)


if missing_change_groups:

    raise AssertionError(
        "Change groups missing from review file:\n"
        + "\n".join(
            sorted(
                missing_change_groups
            )
        )
    )


if (
    set(
        CHANGE_TARGETS
    )
    != set(
        EXPECTED_ORIGINAL_LABELS
    )
):

    raise AssertionError(
        "CHANGE_TARGETS and "
        "EXPECTED_ORIGINAL_LABELS "
        "do not contain identical group IDs."
    )


if (
    set(
        CHANGE_TARGETS
    )
    != set(
        RATIONALES
    )
):

    raise AssertionError(
        "CHANGE_TARGETS and RATIONALES "
        "do not contain identical group IDs."
    )


for review_id, expected_original in (
    EXPECTED_ORIGINAL_LABELS.items()
):

    observed_labels = set(
        review_df.loc[
            review_df[
                "review_id"
            ]
            == review_id,
            "complementarity_locus",
        ]
        .unique()
    )

    if observed_labels != {
        expected_original
    }:

        raise AssertionError(
            f"{review_id}: expected original locus "
            f"{expected_original}, found "
            f"{sorted(observed_labels)}."
        )


# =============================================================================
# HARD QA — REVIEW ROWS MUST EXIST IN FULL EVENT + STATE FILE
# =============================================================================

review_ids_set = set(
    review_df[
        "semantic_unit_id"
    ]
)


full_ids_set = set(
    full_df[
        "semantic_unit_id"
    ]
)


missing_from_full = (
    review_ids_set
    - full_ids_set
)


if missing_from_full:

    raise AssertionError(
        "Review semantic_unit_ids missing from "
        "full EVENT + STATE audit:\n"
        + "\n".join(
            sorted(
                missing_from_full
            )
        )
    )


# =============================================================================
# BUILD OCCURRENCE-LEVEL ADJUDICATION RECORD
# =============================================================================

record_df = review_df.copy()


record_df = record_df.rename(
    columns={
        "complementarity_locus":
            "original_complementarity_locus",

        "quadrant_derived":
            "original_quadrant_derived",

        "adjudication_status":
            "previous_adjudication_status",
    }
)


record_df[
    "adjudicated_complementarity_locus"
] = record_df.apply(
    lambda row:
        CHANGE_TARGETS.get(
            row["review_id"],
            row[
                "original_complementarity_locus"
            ],
        ),
    axis=1,
)


record_df[
    "decision"
] = record_df.apply(
    lambda row:
        (
            "CHANGE"
            if (
                row[
                    "original_complementarity_locus"
                ]
                != row[
                    "adjudicated_complementarity_locus"
                ]
            )
            else "KEEP"
        ),
    axis=1,
)


record_df[
    "adjudication_rationale"
] = record_df.apply(
    lambda row:
        (
            RATIONALES[
                row["review_id"]
            ]
            if row[
                "decision"
            ]
            == "CHANGE"
            else (
                "Existing complementarity-locus label retained "
                "after AI-assisted manual occurrence-level review "
                "under Strategic Repositioning Codebook V2.0."
            )
        ),
    axis=1,
)


record_df[
    "projected_quadrant_derived"
] = record_df.apply(
    lambda row:
        derive_quadrant(
            row[
                "market_scope"
            ],
            row[
                "adjudicated_complementarity_locus"
            ],
        ),
    axis=1,
)


record_df[
    "complementarity_adjudication_status"
] = ADJUDICATION_STATUS


record_df[
    "adjudication_method"
] = (
    "AI-assisted manual occurrence-level review"
)


record_df[
    "adjudication_record_version"
] = "v1"


# =============================================================================
# HARD QA — DECISION COUNTS
# =============================================================================

decision_counts = (
    record_df[
        "decision"
    ]
    .value_counts()
)


change_rows = int(
    decision_counts.get(
        "CHANGE",
        0,
    )
)


keep_rows = int(
    decision_counts.get(
        "KEEP",
        0,
    )
)


if change_rows != 36:

    raise AssertionError(
        f"Expected 36 CHANGE rows, "
        f"found {change_rows:,}."
    )


if keep_rows != 78:

    raise AssertionError(
        f"Expected 78 KEEP rows, "
        f"found {keep_rows:,}."
    )


if (
    change_rows
    + keep_rows
    != 114
):

    raise AssertionError(
        "KEEP + CHANGE does not equal "
        "114 review occurrences."
    )


changed_groups = sorted(
    record_df.loc[
        record_df[
            "decision"
        ]
        == "CHANGE",
        "review_id",
    ]
    .unique()
    .tolist()
)


if len(changed_groups) != 17:

    raise AssertionError(
        f"Expected 17 changed groups, "
        f"found {len(changed_groups):,}."
    )


if set(
    changed_groups
) != set(
    CHANGE_TARGETS
):

    raise AssertionError(
        "Observed changed groups do not match "
        "the configured CHANGE_TARGETS."
    )


# =============================================================================
# BUILD PROJECTED FULL 305-ROW DISTRIBUTION
#
# This does NOT modify the source full audit file.
# =============================================================================

decision_map = (
    record_df
    .set_index(
        "semantic_unit_id"
    )[
        "adjudicated_complementarity_locus"
    ]
    .to_dict()
)


projected_full_df = (
    full_df.copy()
)


projected_full_df[
    "projected_complementarity_locus"
] = projected_full_df.apply(
    lambda row:
        decision_map.get(
            row[
                "semantic_unit_id"
            ],
            row[
                "complementarity_locus"
            ],
        ),
    axis=1,
)


observed_full_counts_after = counts_as_dict(
    projected_full_df[
        "projected_complementarity_locus"
    ],
    EXPECTED_FULL_COUNTS_AFTER.keys(),
)


if (
    observed_full_counts_after
    != EXPECTED_FULL_COUNTS_AFTER
):

    raise AssertionError(
        "Projected full EVENT + STATE locus "
        "distribution does not match expectation.\n"
        f"Expected: {EXPECTED_FULL_COUNTS_AFTER}\n"
        f"Observed: {observed_full_counts_after}"
    )


if sum(
    observed_full_counts_after.values()
) != 305:

    raise AssertionError(
        "Projected full locus counts "
        "do not sum to 305."
    )


# =============================================================================
# CHANGED OCCURRENCES ONLY
# =============================================================================

changed_df = (
    record_df[
        record_df[
            "decision"
        ]
        == "CHANGE"
    ]
    .copy()
)


changed_df = (
    changed_df
    .sort_values(
        by=[
            "review_id",
            "year",
            "semantic_unit_id",
        ]
    )
    .reset_index(
        drop=True
    )
)


# =============================================================================
# RECORD COLUMN ORDER
# =============================================================================

front_columns = [
    "review_id",
    "semantic_unit_id",
    "year",
    "strategic_relevance",
    "event_type",
    "event_status",
    "market_scope",
    "original_complementarity_locus",
    "adjudicated_complementarity_locus",
    "decision",
    "original_quadrant_derived",
    "projected_quadrant_derived",
    "adjudication_rationale",
    "adjudication_method",
    "complementarity_adjudication_status",
    "adjudication_record_version",
    "codebook_version",
    "baseline_version",
    "annotation_round",
    "previous_adjudication_status",
    "source_file",
    "text",
]


remaining_columns = [
    column
    for column
    in record_df.columns
    if column
    not in front_columns
]


record_df = record_df[
    front_columns
    + remaining_columns
]


changed_df = changed_df[
    [
        column
        for column
        in record_df.columns
        if column
        in changed_df.columns
    ]
]


# =============================================================================
# GROUP-LEVEL CHANGE SUMMARY
# =============================================================================

changed_group_summary = (
    changed_df
    .groupby(
        [
            "review_id",
            "original_complementarity_locus",
            "adjudicated_complementarity_locus",
        ],
        as_index=False,
    )
    .agg(
        occurrence_count=(
            "semantic_unit_id",
            "size",
        ),
        years=(
            "year",
            lambda s:
                ",".join(
                    str(value)
                    for value
                    in sorted(
                        set(s)
                    )
                ),
        ),
    )
)


# =============================================================================
# SAVE CSV FILES
# =============================================================================

record_df.to_csv(
    RECORD_FILE,
    index=False,
    encoding="utf-8-sig",
)


changed_df.to_csv(
    CHANGED_FILE,
    index=False,
    encoding="utf-8-sig",
)


# =============================================================================
# SUMMARY JSON
# =============================================================================

summary = {

    "adjudication_record_version":
        "v1",

    "source_review_file":
        REVIEW_FILE.name,

    "source_full_event_state_file":
        FULL_EVENT_STATE_FILE.name,

    "codebook_version":
        "2.0",

    "adjudication_method":
        "AI-assisted manual occurrence-level review",

    "adjudication_status":
        ADJUDICATION_STATUS,

    "review_occurrences":
        int(
            len(record_df)
        ),

    "review_groups":
        int(
            review_group_count
        ),

    "keep_rows":
        keep_rows,

    "change_rows":
        change_rows,

    "changed_groups":
        int(
            len(changed_groups)
        ),

    "changed_group_ids":
        changed_groups,

    "review_locus_counts_before":
        observed_review_counts,

    "full_event_state_counts_before":
        observed_full_counts_before,

    "projected_full_event_state_counts_after":
        observed_full_counts_after,

    "changed_group_summary":
        changed_group_summary.to_dict(
            orient="records"
        ),

    "methodological_note":
        (
            "This file records complementarity-locus adjudication "
            "decisions only. The source annotation workbook has not "
            "been modified. Decisions were made at occurrence level "
            "after group-level triage. The process is AI-assisted "
            "manual adjudication and does not constitute independent "
            "human double coding or inter-rater reliability testing."
        ),

    "quadrant_note":
        (
            "Projected quadrant values are derived only for QA. "
            "Quadrants must be recomputed when the adjudicated locus "
            "labels are later applied to the annotation workbook."
        ),
}


with SUMMARY_FILE.open(
    "w",
    encoding="utf-8",
) as file:

    json.dump(
        summary,
        file,
        indent=2,
        ensure_ascii=False,
    )


# =============================================================================
# REPORT
# =============================================================================

print(
    "\n"
    + "=" * 78
)

print(
    "ADJUDICATION DECISION SUMMARY"
)

print(
    "=" * 78
)


print(
    f"\nReview occurrences: "
    f"{len(record_df):,}"
)

print(
    f"Review groups: "
    f"{review_group_count:,}"
)

print(
    f"KEEP rows: "
    f"{keep_rows:,}"
)

print(
    f"CHANGE rows: "
    f"{change_rows:,}"
)

print(
    f"Changed groups: "
    f"{len(changed_groups):,}"
)


print(
    "\nChanged groups:"
)

for review_id in changed_groups:

    group_rows = changed_df[
        changed_df[
            "review_id"
        ]
        == review_id
    ]

    original_label = (
        group_rows[
            "original_complementarity_locus"
        ]
        .iloc[0]
    )

    adjudicated_label = (
        group_rows[
            "adjudicated_complementarity_locus"
        ]
        .iloc[0]
    )

    print(
        f"{review_id}: "
        f"{len(group_rows)} occurrence(s), "
        f"{original_label} -> "
        f"{adjudicated_label}"
    )


print(
    "\nFull EVENT + STATE locus totals BEFORE:"
)

for label in [
    "INTERNAL",
    "EXTERNAL",
    "MIXED",
    "AMBIGUOUS",
    "NOT_APPLICABLE",
]:

    print(
        f"{label}: "
        f"{observed_full_counts_before[label]}"
    )


print(
    "\nProjected full EVENT + STATE locus totals AFTER:"
)

for label in [
    "INTERNAL",
    "EXTERNAL",
    "MIXED",
    "AMBIGUOUS",
    "NOT_APPLICABLE",
]:

    print(
        f"{label}: "
        f"{observed_full_counts_after[label]}"
    )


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


print(
    RECORD_FILE
)

print(
    CHANGED_FILE
)

print(
    SUMMARY_FILE
)


print(
    "\n"
    + "=" * 78
)

print(
    "COMPLEMENTARITY LOCUS ADJUDICATION RECORD COMPLETE"
)

print(
    "=" * 78
)


print(
    "\nNo annotation workbook was modified."
)

print(
    "STATUS: PASS"
)