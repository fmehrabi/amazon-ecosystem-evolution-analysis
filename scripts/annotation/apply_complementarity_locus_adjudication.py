from pathlib import Path
import shutil

import pandas as pd
from openpyxl import load_workbook


# =============================================================================
# PATHS
# =============================================================================

PROJECT_ROOT = Path(
    r"D:\Ecosystem_ML_Research"
)

SOURCE_WORKBOOK = (
    PROJECT_ROOT
    / "data"
    / "annotation"
    / "AMZN_2020_2025_full_annotation_gold_candidate_v2_1_market_scope_adjudicated.xlsx"
)

DECISION_RECORD = (
    PROJECT_ROOT
    / "results"
    / "complementarity_locus_adjudication"
    / "AMZN_complementarity_locus_adjudication_record_v1.csv"
)

OUTPUT_WORKBOOK = (
    PROJECT_ROOT
    / "data"
    / "annotation"
    / "AMZN_2020_2025_full_annotation_gold_candidate_v2_2_complementarity_locus_adjudicated.xlsx"
)


ANNOTATION_SHEET = "Annotation"

ADJUDICATION_SHEET = (
    "ComplementarityAdjudication"
)

NEW_ADJUDICATION_STATUS = (
    "AI_ASSISTED_MANUAL_COMPLEMENTARITY_LOCUS_ADJUDICATED_V1"
)


# =============================================================================
# QUADRANT DERIVATION
# =============================================================================

def normalize_label(value):

    if value is None:
        return ""

    return str(value).strip().upper()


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


# =============================================================================
# START
# =============================================================================

print("=" * 78)
print("APPLY COMPLEMENTARITY LOCUS ADJUDICATION")
print("=" * 78)


if not SOURCE_WORKBOOK.exists():

    raise FileNotFoundError(
        f"Source workbook not found:\n"
        f"{SOURCE_WORKBOOK}"
    )


if not DECISION_RECORD.exists():

    raise FileNotFoundError(
        f"Decision record not found:\n"
        f"{DECISION_RECORD}"
    )


# =============================================================================
# LOAD DECISION RECORD
# =============================================================================

decision_df = pd.read_csv(
    DECISION_RECORD,
    keep_default_na=False,
)


print(
    f"\nDecision rows loaded: "
    f"{len(decision_df):,}"
)


if len(decision_df) != 114:

    raise AssertionError(
        f"Expected 114 decision rows, "
        f"found {len(decision_df):,}."
    )


if (
    decision_df[
        "semantic_unit_id"
    ]
    .duplicated()
    .any()
):

    raise AssertionError(
        "Duplicate semantic_unit_id values "
        "found in decision record."
    )


decision_counts = (
    decision_df[
        "decision"
    ]
    .value_counts()
)


keep_count = int(
    decision_counts.get(
        "KEEP",
        0,
    )
)


change_count = int(
    decision_counts.get(
        "CHANGE",
        0,
    )
)


if keep_count != 78:

    raise AssertionError(
        f"Expected 78 KEEP rows, "
        f"found {keep_count:,}."
    )


if change_count != 36:

    raise AssertionError(
        f"Expected 36 CHANGE rows, "
        f"found {change_count:,}."
    )


print(
    f"KEEP decisions: "
    f"{keep_count:,}"
)

print(
    f"CHANGE decisions: "
    f"{change_count:,}"
)


# =============================================================================
# COPY SOURCE WORKBOOK
#
# The V2.1 source remains untouched.
# =============================================================================

OUTPUT_WORKBOOK.parent.mkdir(
    parents=True,
    exist_ok=True,
)


shutil.copy2(
    SOURCE_WORKBOOK,
    OUTPUT_WORKBOOK,
)


print(
    "\nSource workbook copied to new V2.2 output."
)


# =============================================================================
# LOAD OUTPUT WORKBOOK
# =============================================================================

workbook = load_workbook(
    OUTPUT_WORKBOOK
)


if ANNOTATION_SHEET not in workbook.sheetnames:

    raise AssertionError(
        f"Sheet '{ANNOTATION_SHEET}' "
        "not found."
    )


worksheet = workbook[
    ANNOTATION_SHEET
]


print(
    f"Workbook sheets: "
    f"{workbook.sheetnames}"
)


# =============================================================================
# BUILD HEADER MAP
# =============================================================================

header_map = {}


for cell in worksheet[1]:

    if cell.value is not None:

        header_map[
            str(cell.value).strip()
        ] = cell.column


required_columns = {
    "semantic_unit_id",
    "market_scope",
    "complementarity_locus",
    "quadrant_derived",
    "adjudication_status",
}


missing_columns = (
    required_columns
    - set(header_map)
)


if missing_columns:

    raise AssertionError(
        "Required Annotation columns missing:\n"
        + "\n".join(
            sorted(
                missing_columns
            )
        )
    )


# =============================================================================
# BUILD SEMANTIC UNIT ROW INDEX
# =============================================================================

semantic_id_column = (
    header_map[
        "semantic_unit_id"
    ]
)


row_by_semantic_id = {}


for row_number in range(
    2,
    worksheet.max_row + 1,
):

    semantic_unit_id = worksheet.cell(
        row=row_number,
        column=semantic_id_column,
    ).value

    if semantic_unit_id is None:
        continue

    semantic_unit_id = str(
        semantic_unit_id
    ).strip()

    if semantic_unit_id in row_by_semantic_id:

        raise AssertionError(
            "Duplicate semantic_unit_id "
            f"in workbook: {semantic_unit_id}"
        )

    row_by_semantic_id[
        semantic_unit_id
    ] = row_number


annotation_row_count = len(
    row_by_semantic_id
)


print(
    f"\nAnnotation rows indexed: "
    f"{annotation_row_count:,}"
)


if annotation_row_count != 1396:

    raise AssertionError(
        f"Expected 1,396 Annotation rows, "
        f"found {annotation_row_count:,}."
    )


# =============================================================================
# VERIFY ALL DECISION IDS EXIST
# =============================================================================

decision_ids = set(
    decision_df[
        "semantic_unit_id"
    ].astype(str)
)


workbook_ids = set(
    row_by_semantic_id
)


missing_ids = (
    decision_ids
    - workbook_ids
)


if missing_ids:

    raise AssertionError(
        "Decision semantic_unit_ids missing "
        "from Annotation sheet:\n"
        + "\n".join(
            sorted(
                missing_ids
            )
        )
    )


# =============================================================================
# SNAPSHOT BEFORE CHANGES
# =============================================================================

tracked_columns = [
    "complementarity_locus",
    "quadrant_derived",
    "adjudication_status",
]


before_values = {}


for semantic_unit_id in decision_ids:

    row_number = row_by_semantic_id[
        semantic_unit_id
    ]

    before_values[
        semantic_unit_id
    ] = {
        column:
            worksheet.cell(
                row=row_number,
                column=header_map[column],
            ).value
        for column
        in tracked_columns
    }


# =============================================================================
# APPLY DECISIONS
# =============================================================================

locus_change_count = 0

quadrant_change_count = 0

status_change_count = 0


for _, decision in decision_df.iterrows():

    semantic_unit_id = str(
        decision[
            "semantic_unit_id"
        ]
    ).strip()

    row_number = row_by_semantic_id[
        semantic_unit_id
    ]


    original_locus = normalize_label(
        worksheet.cell(
            row=row_number,
            column=header_map[
                "complementarity_locus"
            ],
        ).value
    )


    expected_original_locus = normalize_label(
        decision[
            "original_complementarity_locus"
        ]
    )


    if (
        original_locus
        != expected_original_locus
    ):

        raise AssertionError(
            f"{semantic_unit_id}: "
            "source workbook locus does not match "
            "decision record.\n"
            f"Workbook: {original_locus}\n"
            f"Decision record: "
            f"{expected_original_locus}"
        )


    adjudicated_locus = normalize_label(
        decision[
            "adjudicated_complementarity_locus"
        ]
    )


    market_scope = normalize_label(
        worksheet.cell(
            row=row_number,
            column=header_map[
                "market_scope"
            ],
        ).value
    )


    expected_quadrant = derive_quadrant(
        market_scope,
        adjudicated_locus,
    )


    record_projected_quadrant = (
        normalize_label(
            decision[
                "projected_quadrant_derived"
            ]
        )
    )


    if (
        expected_quadrant
        != record_projected_quadrant
    ):

        raise AssertionError(
            f"{semantic_unit_id}: "
            "quadrant derivation mismatch.\n"
            f"Calculated: {expected_quadrant}\n"
            f"Decision record: "
            f"{record_projected_quadrant}"
        )


    # -------------------------------------------------------------------------
    # Complementarity locus
    # -------------------------------------------------------------------------

    locus_cell = worksheet.cell(
        row=row_number,
        column=header_map[
            "complementarity_locus"
        ],
    )


    if (
        normalize_label(
            locus_cell.value
        )
        != adjudicated_locus
    ):

        locus_change_count += 1


    locus_cell.value = (
        adjudicated_locus
    )


    # -------------------------------------------------------------------------
    # Derived quadrant
    # -------------------------------------------------------------------------

    quadrant_cell = worksheet.cell(
        row=row_number,
        column=header_map[
            "quadrant_derived"
        ],
    )


    if (
        normalize_label(
            quadrant_cell.value
        )
        != expected_quadrant
    ):

        quadrant_change_count += 1


    quadrant_cell.value = (
        expected_quadrant
    )


    # -------------------------------------------------------------------------
    # Adjudication status
    # -------------------------------------------------------------------------

    status_cell = worksheet.cell(
        row=row_number,
        column=header_map[
            "adjudication_status"
        ],
    )


    if (
        str(
            status_cell.value
            or ""
        ).strip()
        != NEW_ADJUDICATION_STATUS
    ):

        status_change_count += 1


    status_cell.value = (
        NEW_ADJUDICATION_STATUS
    )


# =============================================================================
# HARD QA — APPLIED COUNTS
# =============================================================================

if locus_change_count != 36:

    raise AssertionError(
        f"Expected exactly 36 locus changes, "
        f"found {locus_change_count:,}."
    )


if status_change_count != 114:

    raise AssertionError(
        f"Expected adjudication status to be updated "
        f"for 114 reviewed occurrences, "
        f"found {status_change_count:,}."
    )


print(
    "\nApplied changes:"
)

print(
    f"Complementarity locus changed: "
    f"{locus_change_count:,}"
)

print(
    f"Quadrant changed: "
    f"{quadrant_change_count:,}"
)

print(
    f"Adjudication status changed: "
    f"{status_change_count:,}"
)


# =============================================================================
# VERIFY KEEP ROWS REALLY KEPT THEIR LOCUS
# =============================================================================

keep_df = decision_df[
    decision_df[
        "decision"
    ]
    == "KEEP"
]


for _, decision in keep_df.iterrows():

    semantic_unit_id = str(
        decision[
            "semantic_unit_id"
        ]
    ).strip()

    row_number = row_by_semantic_id[
        semantic_unit_id
    ]

    current_locus = normalize_label(
        worksheet.cell(
            row=row_number,
            column=header_map[
                "complementarity_locus"
            ],
        ).value
    )

    original_locus = normalize_label(
        decision[
            "original_complementarity_locus"
        ]
    )

    if current_locus != original_locus:

        raise AssertionError(
            f"KEEP row changed unexpectedly: "
            f"{semantic_unit_id}"
        )


# =============================================================================
# ADD ADJUDICATION SHEET
# =============================================================================

if ADJUDICATION_SHEET in workbook.sheetnames:

    del workbook[
        ADJUDICATION_SHEET
    ]


adjudication_ws = workbook.create_sheet(
    ADJUDICATION_SHEET
)


for column_number, column_name in enumerate(
    decision_df.columns,
    start=1,
):

    adjudication_ws.cell(
        row=1,
        column=column_number,
        value=column_name,
    )


for row_number, row_values in enumerate(
    decision_df.itertuples(
        index=False,
        name=None,
    ),
    start=2,
):

    for column_number, value in enumerate(
        row_values,
        start=1,
    ):

        adjudication_ws.cell(
            row=row_number,
            column=column_number,
            value=value,
        )


# =============================================================================
# SAVE
# =============================================================================

workbook.save(
    OUTPUT_WORKBOOK
)


print(
    "\nWorkbook saved."
)


# =============================================================================
# REOPEN FOR FINAL QA
# =============================================================================

qa_workbook = load_workbook(
    OUTPUT_WORKBOOK,
    data_only=False,
)


qa_ws = qa_workbook[
    ANNOTATION_SHEET
]


qa_header_map = {}


for cell in qa_ws[1]:

    if cell.value is not None:

        qa_header_map[
            str(cell.value).strip()
        ] = cell.column


qa_row_by_id = {}


for row_number in range(
    2,
    qa_ws.max_row + 1,
):

    semantic_unit_id = qa_ws.cell(
        row=row_number,
        column=qa_header_map[
            "semantic_unit_id"
        ],
    ).value

    if semantic_unit_id is None:
        continue

    qa_row_by_id[
        str(
            semantic_unit_id
        ).strip()
    ] = row_number


# =============================================================================
# FINAL QA — ALL 114 DECISIONS
# =============================================================================

for _, decision in decision_df.iterrows():

    semantic_unit_id = str(
        decision[
            "semantic_unit_id"
        ]
    ).strip()

    row_number = qa_row_by_id[
        semantic_unit_id
    ]


    observed_locus = normalize_label(
        qa_ws.cell(
            row=row_number,
            column=qa_header_map[
                "complementarity_locus"
            ],
        ).value
    )


    expected_locus = normalize_label(
        decision[
            "adjudicated_complementarity_locus"
        ]
    )


    if observed_locus != expected_locus:

        raise AssertionError(
            f"Final QA failed for locus: "
            f"{semantic_unit_id}"
        )


    observed_quadrant = normalize_label(
        qa_ws.cell(
            row=row_number,
            column=qa_header_map[
                "quadrant_derived"
            ],
        ).value
    )


    expected_quadrant = normalize_label(
        decision[
            "projected_quadrant_derived"
        ]
    )


    if (
        observed_quadrant
        != expected_quadrant
    ):

        raise AssertionError(
            f"Final QA failed for quadrant: "
            f"{semantic_unit_id}"
        )


    observed_status = str(
        qa_ws.cell(
            row=row_number,
            column=qa_header_map[
                "adjudication_status"
            ],
        ).value
        or ""
    ).strip()


    if (
        observed_status
        != NEW_ADJUDICATION_STATUS
    ):

        raise AssertionError(
            f"Final QA failed for status: "
            f"{semantic_unit_id}"
        )


# =============================================================================
# FINAL QA — EVENT + STATE DISTRIBUTION
# =============================================================================

strategic_relevance_column = (
    qa_header_map[
        "strategic_relevance"
    ]
)


locus_column = (
    qa_header_map[
        "complementarity_locus"
    ]
)


event_state_loci = []


for row_number in range(
    2,
    qa_ws.max_row + 1,
):

    relevance = normalize_label(
        qa_ws.cell(
            row=row_number,
            column=strategic_relevance_column,
        ).value
    )

    if relevance not in {
        "EVENT",
        "STATE",
    }:
        continue


    locus = normalize_label(
        qa_ws.cell(
            row=row_number,
            column=locus_column,
        ).value
    )


    event_state_loci.append(
        locus
    )


if len(event_state_loci) != 305:

    raise AssertionError(
        f"Expected 305 EVENT + STATE rows, "
        f"found {len(event_state_loci):,}."
    )


event_state_counts = (
    pd.Series(
        event_state_loci
    )
    .value_counts()
    .to_dict()
)


expected_counts = {
    "INTERNAL": 111,
    "EXTERNAL": 54,
    "MIXED": 80,
    "AMBIGUOUS": 13,
    "NOT_APPLICABLE": 47,
}


observed_counts = {
    label: int(
        event_state_counts.get(
            label,
            0,
        )
    )
    for label
    in expected_counts
}


if observed_counts != expected_counts:

    raise AssertionError(
        "Final EVENT + STATE locus distribution "
        "does not match expectation.\n"
        f"Expected: {expected_counts}\n"
        f"Observed: {observed_counts}"
    )


# =============================================================================
# FINAL REPORT
# =============================================================================

print(
    "\n"
    + "=" * 78
)

print(
    "FINAL QA"
)

print(
    "=" * 78
)


print(
    "\nEVENT + STATE complementarity locus:"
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
        f"{observed_counts[label]}"
    )


print(
    "\nSheets preserved / created:"
)


for sheet_name in qa_workbook.sheetnames:

    print(
        f"- {sheet_name}"
    )


print(
    "\n"
    + "=" * 78
)

print(
    "OUTPUT"
)

print(
    "=" * 78
)


print(
    OUTPUT_WORKBOOK
)


print(
    "\n"
    + "=" * 78
)

print(
    "COMPLEMENTARITY LOCUS ADJUDICATION APPLIED"
)

print(
    "=" * 78
)


print(
    "\nSource V2.1 workbook was not modified."
)

print(
    "36 complementarity-locus labels were changed."
)

print(
    "114 reviewed occurrences received the complementarity adjudication status."
)

print(
    "ComplementarityAdjudication sheet was added."
)

print(
    "STATUS: PASS"
)