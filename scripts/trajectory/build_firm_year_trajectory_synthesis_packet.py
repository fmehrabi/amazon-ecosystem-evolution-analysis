from pathlib import Path
import csv
import json
import re
from collections import Counter, defaultdict


# =============================================================================
# PATHS
# =============================================================================

PROJECT_ROOT = Path(
    r"D:\Ecosystem_ML_Research"
)

SOURCE_FILE = (
    PROJECT_ROOT
    / "results"
    / "trajectory_evidence_audit_v2_2"
    / "AMZN_full_trajectory_evidence_v2_2.csv"
)

OUTPUT_DIR = (
    PROJECT_ROOT
    / "results"
    / "firm_year_trajectory_synthesis_v1"
)

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True,
)


YEAR_SUMMARY_FILE = (
    OUTPUT_DIR
    / "AMZN_firm_year_synthesis_summary_v1.csv"
)

EVIDENCE_PACKET_FILE = (
    OUTPUT_DIR
    / "AMZN_firm_year_evidence_packet_v1.csv"
)

EVENT_PACKET_FILE = (
    OUTPUT_DIR
    / "AMZN_firm_year_event_packet_v1.csv"
)

PERSISTENCE_FILE = (
    OUTPUT_DIR
    / "AMZN_cross_year_persistence_candidates_v1.csv"
)

SUMMARY_JSON_FILE = (
    OUTPUT_DIR
    / "AMZN_firm_year_trajectory_synthesis_packet_v1.json"
)


# =============================================================================
# FROZEN EXPECTATIONS FROM TRAJECTORY EVIDENCE AUDIT V2.2
# =============================================================================

EXPECTED_YEARS = [
    2020,
    2021,
    2022,
    2023,
    2024,
    2025,
]


EXPECTED_ROWS_BY_YEAR = {
    2020: 45,
    2021: 50,
    2022: 52,
    2023: 52,
    2024: 53,
    2025: 53,
}


EXPECTED_STRATEGIC_RELEVANCE_TOTALS = {
    "EVENT": 88,
    "STATE": 217,
}


EXPECTED_MARKET_SCOPE_TOTALS = {
    "CURRENT": 207,
    "NEW": 0,
    "AMBIGUOUS": 11,
    "NOT_APPLICABLE": 87,
}


EXPECTED_LOCUS_TOTALS = {
    "INTERNAL": 111,
    "EXTERNAL": 54,
    "MIXED": 80,
    "AMBIGUOUS": 13,
    "NOT_APPLICABLE": 47,
}


EXPECTED_EVENT_TYPE_TOTALS = {
    "ACQUISITION": 3,
    "AMBIGUOUS": 11,
    "INTERNAL_DEVELOPMENT": 35,
    "MARKET_EXPANSION": 30,
    "OTHER_STRATEGIC_EVENT": 8,
    "RESTRUCTURING": 1,
}


EXPECTED_EVENT_STATUS_TOTALS = {
    "AMBIGUOUS": 1,
    "COMPLETED_OR_ONGOING": 63,
    "PLANNED_OR_COMMITTED": 24,
}


EXPECTED_SYNTHESIS_BUCKET_TOTALS = {
    "Q1_CURRENT_INTERNAL": 73,
    "Q2_CURRENT_EXTERNAL": 25,
    "CURRENT_MIXED": 62,
    "CURRENT_AMBIGUOUS_LOCUS": 6,
    "CURRENT_NOT_APPLICABLE_LOCUS": 41,
    "AMBIGUOUS_SCOPE": 11,
    "NOT_APPLICABLE_SCOPE": 87,
}


# =============================================================================
# HELPERS
# =============================================================================

def normalize_label(value):

    if value is None:
        return "NOT_APPLICABLE"

    value = str(value).strip().upper()

    if value in {
        "",
        "NA",
        "N/A",
        "NONE",
        "NULL",
        "NAN",
    }:
        return "NOT_APPLICABLE"

    return value


def normalize_text(value):

    if value is None:
        return ""

    value = str(value).strip().lower()

    value = re.sub(
        r"\s+",
        " ",
        value,
    )

    return value


def join_unique(values):

    cleaned = {
        str(value).strip()
        for value in values
        if str(value).strip()
    }

    return " | ".join(
        sorted(cleaned)
    )


def counts_for_labels(
    rows,
    column,
    labels,
):

    counter = Counter(
        normalize_label(
            row.get(
                column,
                "",
            )
        )
        for row in rows
    )

    return {
        label: int(
            counter.get(
                label,
                0,
            )
        )
        for label in labels
    }


def derive_synthesis_bucket(row):

    scope = normalize_label(
        row.get(
            "market_scope",
            "",
        )
    )

    locus = normalize_label(
        row.get(
            "complementarity_locus",
            "",
        )
    )

    # -------------------------------------------------------------------------
    # CURRENT market/domain
    # -------------------------------------------------------------------------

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
        scope == "CURRENT"
        and locus == "MIXED"
    ):
        return "CURRENT_MIXED"

    if (
        scope == "CURRENT"
        and locus == "AMBIGUOUS"
    ):
        return "CURRENT_AMBIGUOUS_LOCUS"

    if (
        scope == "CURRENT"
        and locus == "NOT_APPLICABLE"
    ):
        return "CURRENT_NOT_APPLICABLE_LOCUS"

    # -------------------------------------------------------------------------
    # NEW market/domain
    #
    # These categories are retained in the logic for methodological
    # completeness, although V2.2 contains zero NEW observations.
    # -------------------------------------------------------------------------

    if (
        scope == "NEW"
        and locus == "INTERNAL"
    ):
        return "Q4_NEW_INTERNAL"

    if (
        scope == "NEW"
        and locus == "EXTERNAL"
    ):
        return "Q3_NEW_EXTERNAL"

    if (
        scope == "NEW"
        and locus == "MIXED"
    ):
        return "NEW_MIXED"

    if (
        scope == "NEW"
        and locus == "AMBIGUOUS"
    ):
        return "NEW_AMBIGUOUS_LOCUS"

    if (
        scope == "NEW"
        and locus == "NOT_APPLICABLE"
    ):
        return "NEW_NOT_APPLICABLE_LOCUS"

    # -------------------------------------------------------------------------
    # Unresolved / non-quadrant evidence
    # -------------------------------------------------------------------------

    if scope == "AMBIGUOUS":
        return "AMBIGUOUS_SCOPE"

    if scope == "NOT_APPLICABLE":
        return "NOT_APPLICABLE_SCOPE"

    return "OTHER_UNRESOLVED"


def synthesis_priority_class(row):

    relevance = normalize_label(
        row.get(
            "strategic_relevance",
            "",
        )
    )

    event_type = normalize_label(
        row.get(
            "event_type",
            "",
        )
    )

    bucket = derive_synthesis_bucket(
        row
    )

    if relevance == "EVENT":

        if event_type in {
            "ACQUISITION",
            "RESTRUCTURING",
        }:
            return "A_STRUCTURAL_EVENT"

        if event_type == "INTERNAL_DEVELOPMENT":
            return "B_INTERNAL_DEVELOPMENT_EVENT"

        if event_type == "MARKET_EXPANSION":
            return "C_MARKET_EXPANSION_EVENT"

        return "D_OTHER_EVENT"

    if bucket in {
        "Q1_CURRENT_INTERNAL",
        "Q2_CURRENT_EXTERNAL",
        "CURRENT_MIXED",
        "Q3_NEW_EXTERNAL",
        "Q4_NEW_INTERNAL",
        "NEW_MIXED",
    }:
        return "E_ARCHITECTURAL_STATE"

    return "F_UNRESOLVED_OR_NONQUADRANT_STATE"


def event_type_sort_rank(row):

    event_type = normalize_label(
        row.get(
            "event_type",
            "",
        )
    )

    rank = {
        "ACQUISITION": 1,
        "RESTRUCTURING": 2,
        "INTERNAL_DEVELOPMENT": 3,
        "MARKET_EXPANSION": 4,
        "OTHER_STRATEGIC_EVENT": 5,
        "AMBIGUOUS": 6,
        "NOT_APPLICABLE": 7,
    }

    return rank.get(
        event_type,
        99,
    )


def event_status_sort_rank(row):

    status = normalize_label(
        row.get(
            "event_status",
            "",
        )
    )

    rank = {
        "COMPLETED_OR_ONGOING": 1,
        "PLANNED_OR_COMMITTED": 2,
        "AMBIGUOUS": 3,
        "NOT_APPLICABLE": 4,
    }

    return rank.get(
        status,
        99,
    )


def evidence_sort_key(row):

    relevance = normalize_label(
        row.get(
            "strategic_relevance",
            "",
        )
    )

    relevance_rank = (
        1
        if relevance == "EVENT"
        else 2
    )

    return (
        int(
            row["year"]
        ),
        relevance_rank,
        event_type_sort_rank(
            row
        ),
        event_status_sort_rank(
            row
        ),
        str(
            row.get(
                "semantic_unit_id",
                "",
            )
        ),
    )


def write_csv(
    path,
    fieldnames,
    rows,
):

    with path.open(
        "w",
        encoding="utf-8-sig",
        newline="",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
            extrasaction="ignore",
        )

        writer.writeheader()

        writer.writerows(
            rows
        )


# =============================================================================
# LOAD FROZEN V2.2 TRAJECTORY EVIDENCE
# =============================================================================

print("=" * 78)
print("BUILD FIRM-YEAR TRAJECTORY SYNTHESIS PACKET")
print("=" * 78)


if not SOURCE_FILE.exists():

    raise FileNotFoundError(
        f"Source trajectory file not found:\n"
        f"{SOURCE_FILE}"
    )


with SOURCE_FILE.open(
    "r",
    encoding="utf-8-sig",
    newline="",
) as file:

    reader = csv.DictReader(
        file
    )

    source_fieldnames = (
        reader.fieldnames
        or []
    )

    rows = [
        dict(row)
        for row
        in reader
    ]


print(
    f"\nTrajectory evidence rows loaded: "
    f"{len(rows):,}"
)


# =============================================================================
# HARD QA — REQUIRED COLUMNS
# =============================================================================

required_columns = {
    "semantic_unit_id",
    "year",
    "strategic_relevance",
    "event_type",
    "event_status",
    "market_scope",
    "complementarity_locus",
    "quadrant_derived",
    "text",
}


missing_columns = (
    required_columns
    - set(
        source_fieldnames
    )
)


if missing_columns:

    raise AssertionError(
        "Missing required trajectory columns:\n"
        + "\n".join(
            sorted(
                missing_columns
            )
        )
    )


# =============================================================================
# HARD QA — UNIQUE IDS
# =============================================================================

semantic_unit_ids = [
    str(
        row[
            "semantic_unit_id"
        ]
    ).strip()
    for row
    in rows
]


if len(
    semantic_unit_ids
) != len(
    set(
        semantic_unit_ids
    )
):

    raise AssertionError(
        "Duplicate semantic_unit_id values "
        "found in trajectory evidence."
    )


# =============================================================================
# HARD QA — ROW COUNT
# =============================================================================

if len(rows) != 305:

    raise AssertionError(
        f"Expected 305 trajectory-relevant rows, "
        f"found {len(rows):,}."
    )


# =============================================================================
# HARD QA — YEAR COUNTS
# =============================================================================

observed_rows_by_year = Counter(
    int(
        row[
            "year"
        ]
    )
    for row
    in rows
)


observed_rows_by_year = {
    year: int(
        observed_rows_by_year.get(
            year,
            0,
        )
    )
    for year
    in EXPECTED_YEARS
}


if (
    observed_rows_by_year
    != EXPECTED_ROWS_BY_YEAR
):

    raise AssertionError(
        "Unexpected trajectory rows by year.\n"
        f"Expected: {EXPECTED_ROWS_BY_YEAR}\n"
        f"Observed: {observed_rows_by_year}"
    )


# =============================================================================
# HARD QA — STRATEGIC RELEVANCE
# =============================================================================

observed_relevance_totals = counts_for_labels(
    rows,
    "strategic_relevance",
    EXPECTED_STRATEGIC_RELEVANCE_TOTALS.keys(),
)


if (
    observed_relevance_totals
    != EXPECTED_STRATEGIC_RELEVANCE_TOTALS
):

    raise AssertionError(
        "Unexpected strategic-relevance totals.\n"
        f"Expected: {EXPECTED_STRATEGIC_RELEVANCE_TOTALS}\n"
        f"Observed: {observed_relevance_totals}"
    )


# =============================================================================
# HARD QA — MARKET SCOPE
# =============================================================================

observed_market_scope_totals = counts_for_labels(
    rows,
    "market_scope",
    EXPECTED_MARKET_SCOPE_TOTALS.keys(),
)


if (
    observed_market_scope_totals
    != EXPECTED_MARKET_SCOPE_TOTALS
):

    raise AssertionError(
        "Unexpected market-scope totals.\n"
        f"Expected: {EXPECTED_MARKET_SCOPE_TOTALS}\n"
        f"Observed: {observed_market_scope_totals}"
    )


# =============================================================================
# HARD QA — COMPLEMENTARITY LOCUS
# =============================================================================

observed_locus_totals = counts_for_labels(
    rows,
    "complementarity_locus",
    EXPECTED_LOCUS_TOTALS.keys(),
)


if (
    observed_locus_totals
    != EXPECTED_LOCUS_TOTALS
):

    raise AssertionError(
        "Unexpected complementarity-locus totals.\n"
        f"Expected: {EXPECTED_LOCUS_TOTALS}\n"
        f"Observed: {observed_locus_totals}"
    )


# =============================================================================
# HARD QA — EVENT TYPES
# =============================================================================

event_rows = [
    row
    for row
    in rows
    if normalize_label(
        row.get(
            "strategic_relevance",
            "",
        )
    )
    == "EVENT"
]


observed_event_type_totals = counts_for_labels(
    event_rows,
    "event_type",
    EXPECTED_EVENT_TYPE_TOTALS.keys(),
)


if (
    observed_event_type_totals
    != EXPECTED_EVENT_TYPE_TOTALS
):

    raise AssertionError(
        "Unexpected event-type totals.\n"
        f"Expected: {EXPECTED_EVENT_TYPE_TOTALS}\n"
        f"Observed: {observed_event_type_totals}"
    )


# =============================================================================
# HARD QA — EVENT STATUS
# =============================================================================

observed_event_status_totals = counts_for_labels(
    event_rows,
    "event_status",
    EXPECTED_EVENT_STATUS_TOTALS.keys(),
)


if (
    observed_event_status_totals
    != EXPECTED_EVENT_STATUS_TOTALS
):

    raise AssertionError(
        "Unexpected event-status totals.\n"
        f"Expected: {EXPECTED_EVENT_STATUS_TOTALS}\n"
        f"Observed: {observed_event_status_totals}"
    )


# =============================================================================
# DERIVE SYNTHESIS BUCKETS
# =============================================================================

for row in rows:

    row[
        "synthesis_bucket"
    ] = derive_synthesis_bucket(
        row
    )

    row[
        "synthesis_priority_class"
    ] = synthesis_priority_class(
        row
    )


observed_bucket_totals = Counter(
    row[
        "synthesis_bucket"
    ]
    for row
    in rows
)


observed_expected_bucket_totals = {
    label: int(
        observed_bucket_totals.get(
            label,
            0,
        )
    )
    for label
    in EXPECTED_SYNTHESIS_BUCKET_TOTALS
}


if (
    observed_expected_bucket_totals
    != EXPECTED_SYNTHESIS_BUCKET_TOTALS
):

    raise AssertionError(
        "Unexpected synthesis-bucket totals.\n"
        f"Expected: {EXPECTED_SYNTHESIS_BUCKET_TOTALS}\n"
        f"Observed: {observed_expected_bucket_totals}"
    )


unexpected_buckets = (
    set(
        observed_bucket_totals
    )
    - set(
        EXPECTED_SYNTHESIS_BUCKET_TOTALS
    )
)


if unexpected_buckets:

    raise AssertionError(
        "Unexpected synthesis buckets found:\n"
        + "\n".join(
            sorted(
                unexpected_buckets
            )
        )
    )


# =============================================================================
# VERIFY EXISTING AUDIT QUADRANT AGAINST SYNTHESIS DERIVATION
# =============================================================================

for row in rows:

    existing_quadrant = normalize_label(
        row.get(
            "quadrant_derived",
            "",
        )
    )

    bucket = row[
        "synthesis_bucket"
    ]

    if (
        bucket == "Q1_CURRENT_INTERNAL"
        and existing_quadrant
        != "Q1_CURRENT_INTERNAL"
    ):

        raise AssertionError(
            f"{row['semantic_unit_id']}: "
            "Q1 mismatch between frozen audit "
            "and synthesis derivation."
        )


    if (
        bucket == "Q2_CURRENT_EXTERNAL"
        and existing_quadrant
        != "Q2_CURRENT_EXTERNAL"
    ):

        raise AssertionError(
            f"{row['semantic_unit_id']}: "
            "Q2 mismatch between frozen audit "
            "and synthesis derivation."
        )


    if (
        bucket not in {
            "Q1_CURRENT_INTERNAL",
            "Q2_CURRENT_EXTERNAL",
        }
        and existing_quadrant
        != "UNRESOLVED"
    ):

        raise AssertionError(
            f"{row['semantic_unit_id']}: "
            "expected frozen quadrant to be "
            "UNRESOLVED for non-Q1/Q2 evidence, "
            f"found {existing_quadrant}."
        )


# =============================================================================
# CROSS-YEAR EXACT-TEXT GROUPING
#
# This is a persistence-candidate diagnostic only.
# Repeated disclosure is NOT automatically treated as persistence.
# =============================================================================

text_groups = defaultdict(
    list
)


for row in rows:

    normalized_text = normalize_text(
        row.get(
            "text",
            "",
        )
    )

    if normalized_text:

        text_groups[
            normalized_text
        ].append(
            row
        )


persistence_group_keys = []


for normalized_text, group_rows in text_groups.items():

    years = {
        int(
            row[
                "year"
            ]
        )
        for row
        in group_rows
    }

    if len(years) >= 2:

        persistence_group_keys.append(
            normalized_text
        )


persistence_group_keys = sorted(
    persistence_group_keys,
    key=lambda text_key: (
        min(
            int(
                row[
                    "year"
                ]
            )
            for row
            in text_groups[
                text_key
            ]
        ),
        text_key,
    ),
)


persistence_id_by_text = {
    text_key:
        f"PERSIST_{index:03d}"
    for index, text_key
    in enumerate(
        persistence_group_keys,
        start=1,
    )
}


# =============================================================================
# ADD REPEAT / PERSISTENCE INFORMATION TO EVERY EVIDENCE ROW
# =============================================================================

for row in rows:

    normalized_text = normalize_text(
        row.get(
            "text",
            "",
        )
    )

    group_rows = (
        text_groups[
            normalized_text
        ]
        if normalized_text
        else []
    )

    occurrence_count = len(
        group_rows
    )

    distinct_years = sorted(
        {
            int(
                group_row[
                    "year"
                ]
            )
            for group_row
            in group_rows
        }
    )

    year_count = len(
        distinct_years
    )

    row[
        "exact_text_repeat_count"
    ] = occurrence_count

    row[
        "exact_text_year_count"
    ] = year_count

    row[
        "persistence_candidate"
    ] = (
        "YES"
        if year_count >= 2
        else "NO"
    )

    row[
        "persistence_group_id"
    ] = persistence_id_by_text.get(
        normalized_text,
        "",
    )


# =============================================================================
# SORT EVIDENCE PACKET
# =============================================================================

rows.sort(
    key=evidence_sort_key
)


year_order_counter = Counter()


for row in rows:

    year = int(
        row[
            "year"
        ]
    )

    year_order_counter[
        year
    ] += 1

    row[
        "synthesis_order_within_year"
    ] = year_order_counter[
        year
    ]


# =============================================================================
# BUILD YEAR-LEVEL SYNTHESIS SUMMARY
#
# IMPORTANT:
# The script does NOT automatically assign a firm-year configuration.
# Blank synthesis fields are intentionally left for the next
# qualitative-computational synthesis step.
# =============================================================================

year_summary_rows = []


for year in EXPECTED_YEARS:

    year_rows = [
        row
        for row
        in rows
        if int(
            row[
                "year"
            ]
        )
        == year
    ]


    relevance_counts = Counter(
        normalize_label(
            row[
                "strategic_relevance"
            ]
        )
        for row
        in year_rows
    )


    scope_counts = Counter(
        normalize_label(
            row[
                "market_scope"
            ]
        )
        for row
        in year_rows
    )


    locus_counts = Counter(
        normalize_label(
            row[
                "complementarity_locus"
            ]
        )
        for row
        in year_rows
    )


    bucket_counts = Counter(
        row[
            "synthesis_bucket"
        ]
        for row
        in year_rows
    )


    year_event_rows = [
        row
        for row
        in year_rows
        if normalize_label(
            row[
                "strategic_relevance"
            ]
        )
        == "EVENT"
    ]


    event_type_counts = Counter(
        normalize_label(
            row[
                "event_type"
            ]
        )
        for row
        in year_event_rows
    )


    event_status_counts = Counter(
        normalize_label(
            row[
                "event_status"
            ]
        )
        for row
        in year_event_rows
    )


    persistence_candidate_rows = [
        row
        for row
        in year_rows
        if row[
            "persistence_candidate"
        ]
        == "YES"
    ]


    year_summary_rows.append(
        {
            "year":
                year,

            "trajectory_evidence_total":
                len(
                    year_rows
                ),

            "event_count":
                int(
                    relevance_counts.get(
                        "EVENT",
                        0,
                    )
                ),

            "state_count":
                int(
                    relevance_counts.get(
                        "STATE",
                        0,
                    )
                ),

            "market_scope_current_count":
                int(
                    scope_counts.get(
                        "CURRENT",
                        0,
                    )
                ),

            "market_scope_new_count":
                int(
                    scope_counts.get(
                        "NEW",
                        0,
                    )
                ),

            "market_scope_ambiguous_count":
                int(
                    scope_counts.get(
                        "AMBIGUOUS",
                        0,
                    )
                ),

            "market_scope_not_applicable_count":
                int(
                    scope_counts.get(
                        "NOT_APPLICABLE",
                        0,
                    )
                ),

            "locus_internal_count":
                int(
                    locus_counts.get(
                        "INTERNAL",
                        0,
                    )
                ),

            "locus_external_count":
                int(
                    locus_counts.get(
                        "EXTERNAL",
                        0,
                    )
                ),

            "locus_mixed_count":
                int(
                    locus_counts.get(
                        "MIXED",
                        0,
                    )
                ),

            "locus_ambiguous_count":
                int(
                    locus_counts.get(
                        "AMBIGUOUS",
                        0,
                    )
                ),

            "locus_not_applicable_count":
                int(
                    locus_counts.get(
                        "NOT_APPLICABLE",
                        0,
                    )
                ),

            "q1_current_internal_count":
                int(
                    bucket_counts.get(
                        "Q1_CURRENT_INTERNAL",
                        0,
                    )
                ),

            "q2_current_external_count":
                int(
                    bucket_counts.get(
                        "Q2_CURRENT_EXTERNAL",
                        0,
                    )
                ),

            "current_mixed_count":
                int(
                    bucket_counts.get(
                        "CURRENT_MIXED",
                        0,
                    )
                ),

            "current_ambiguous_locus_count":
                int(
                    bucket_counts.get(
                        "CURRENT_AMBIGUOUS_LOCUS",
                        0,
                    )
                ),

            "current_not_applicable_locus_count":
                int(
                    bucket_counts.get(
                        "CURRENT_NOT_APPLICABLE_LOCUS",
                        0,
                    )
                ),

            "ambiguous_scope_count":
                int(
                    bucket_counts.get(
                        "AMBIGUOUS_SCOPE",
                        0,
                    )
                ),

            "not_applicable_scope_count":
                int(
                    bucket_counts.get(
                        "NOT_APPLICABLE_SCOPE",
                        0,
                    )
                ),

            "acquisition_event_count":
                int(
                    event_type_counts.get(
                        "ACQUISITION",
                        0,
                    )
                ),

            "internal_development_event_count":
                int(
                    event_type_counts.get(
                        "INTERNAL_DEVELOPMENT",
                        0,
                    )
                ),

            "market_expansion_event_count":
                int(
                    event_type_counts.get(
                        "MARKET_EXPANSION",
                        0,
                    )
                ),

            "restructuring_event_count":
                int(
                    event_type_counts.get(
                        "RESTRUCTURING",
                        0,
                    )
                ),

            "other_strategic_event_count":
                int(
                    event_type_counts.get(
                        "OTHER_STRATEGIC_EVENT",
                        0,
                    )
                ),

            "ambiguous_event_type_count":
                int(
                    event_type_counts.get(
                        "AMBIGUOUS",
                        0,
                    )
                ),

            "completed_or_ongoing_event_count":
                int(
                    event_status_counts.get(
                        "COMPLETED_OR_ONGOING",
                        0,
                    )
                ),

            "planned_or_committed_event_count":
                int(
                    event_status_counts.get(
                        "PLANNED_OR_COMMITTED",
                        0,
                    )
                ),

            "ambiguous_event_status_count":
                int(
                    event_status_counts.get(
                        "AMBIGUOUS",
                        0,
                    )
                ),

            "cross_year_repeat_evidence_count":
                len(
                    persistence_candidate_rows
                ),

            # -----------------------------------------------------------------
            # MANUAL / NEXT-STAGE SYNTHESIS FIELDS
            #
            # These remain intentionally blank.
            # -----------------------------------------------------------------

            "provisional_firm_year_configuration":
                "",

            "primary_configuration_evidence":
                "",

            "secondary_configuration_evidence":
                "",

            "major_events_summary":
                "",

            "persistent_states_summary":
                "",

            "mixed_architecture_or_counterevidence":
                "",

            "year_to_year_change_interpretation":
                "",

            "synthesis_confidence":
                "",

            "synthesis_note":
                "",
        }
    )


# =============================================================================
# HARD QA — YEAR SUMMARY
# =============================================================================

if len(
    year_summary_rows
) != 6:

    raise AssertionError(
        f"Expected 6 firm-year summary rows, "
        f"found {len(year_summary_rows):,}."
    )


for summary_row in year_summary_rows:

    year = int(
        summary_row[
            "year"
        ]
    )

    if (
        int(
            summary_row[
                "trajectory_evidence_total"
            ]
        )
        != EXPECTED_ROWS_BY_YEAR[
            year
        ]
    ):

        raise AssertionError(
            f"{year}: firm-year summary "
            "does not match frozen trajectory count."
        )


# =============================================================================
# BUILD EVENT-ONLY PACKET
# =============================================================================

event_packet_rows = [
    dict(
        row
    )
    for row
    in rows
    if normalize_label(
        row[
            "strategic_relevance"
        ]
    )
    == "EVENT"
]


if len(
    event_packet_rows
) != 88:

    raise AssertionError(
        f"Expected 88 EVENT rows, "
        f"found {len(event_packet_rows):,}."
    )


# =============================================================================
# BUILD CROSS-YEAR PERSISTENCE CANDIDATE TABLE
# =============================================================================

persistence_rows = []


for normalized_text in persistence_group_keys:

    group_rows = text_groups[
        normalized_text
    ]


    group_rows = sorted(
        group_rows,
        key=evidence_sort_key,
    )


    years = sorted(
        {
            int(
                row[
                    "year"
                ]
            )
            for row
            in group_rows
        }
    )


    strategic_relevance_labels = {
        normalize_label(
            row[
                "strategic_relevance"
            ]
        )
        for row
        in group_rows
    }


    event_type_labels = {
        normalize_label(
            row[
                "event_type"
            ]
        )
        for row
        in group_rows
    }


    market_scope_labels = {
        normalize_label(
            row[
                "market_scope"
            ]
        )
        for row
        in group_rows
    }


    locus_labels = {
        normalize_label(
            row[
                "complementarity_locus"
            ]
        )
        for row
        in group_rows
    }


    synthesis_buckets = {
        derive_synthesis_bucket(
            row
        )
        for row
        in group_rows
    }


    cross_year_label_variation = (
        len(
            strategic_relevance_labels
        )
        > 1
        or len(
            event_type_labels
        )
        > 1
        or len(
            market_scope_labels
        )
        > 1
        or len(
            locus_labels
        )
        > 1
        or len(
            synthesis_buckets
        )
        > 1
    )


    persistence_rows.append(
        {
            "persistence_group_id":
                persistence_id_by_text[
                    normalized_text
                ],

            "occurrence_count":
                len(
                    group_rows
                ),

            "year_count":
                len(
                    years
                ),

            "first_year":
                min(
                    years
                ),

            "last_year":
                max(
                    years
                ),

            "years":
                ",".join(
                    str(
                        year
                    )
                    for year
                    in years
                ),

            "strategic_relevance_labels":
                join_unique(
                    strategic_relevance_labels
                ),

            "event_type_labels":
                join_unique(
                    event_type_labels
                ),

            "market_scope_labels":
                join_unique(
                    market_scope_labels
                ),

            "complementarity_locus_labels":
                join_unique(
                    locus_labels
                ),

            "synthesis_buckets":
                join_unique(
                    synthesis_buckets
                ),

            "cross_year_label_variation":
                (
                    "YES"
                    if cross_year_label_variation
                    else "NO"
                ),

            "semantic_unit_ids":
                " | ".join(
                    str(
                        row[
                            "semantic_unit_id"
                        ]
                    )
                    for row
                    in group_rows
                ),

            "representative_text":
                group_rows[
                    0
                ].get(
                    "text",
                    "",
                ),

            "persistence_interpretation":
                "",

            "manual_review_note":
                "",
        }
    )


# =============================================================================
# OUTPUT COLUMN DEFINITIONS
# =============================================================================

year_summary_fieldnames = [
    "year",
    "trajectory_evidence_total",
    "event_count",
    "state_count",
    "market_scope_current_count",
    "market_scope_new_count",
    "market_scope_ambiguous_count",
    "market_scope_not_applicable_count",
    "locus_internal_count",
    "locus_external_count",
    "locus_mixed_count",
    "locus_ambiguous_count",
    "locus_not_applicable_count",
    "q1_current_internal_count",
    "q2_current_external_count",
    "current_mixed_count",
    "current_ambiguous_locus_count",
    "current_not_applicable_locus_count",
    "ambiguous_scope_count",
    "not_applicable_scope_count",
    "acquisition_event_count",
    "internal_development_event_count",
    "market_expansion_event_count",
    "restructuring_event_count",
    "other_strategic_event_count",
    "ambiguous_event_type_count",
    "completed_or_ongoing_event_count",
    "planned_or_committed_event_count",
    "ambiguous_event_status_count",
    "cross_year_repeat_evidence_count",
    "provisional_firm_year_configuration",
    "primary_configuration_evidence",
    "secondary_configuration_evidence",
    "major_events_summary",
    "persistent_states_summary",
    "mixed_architecture_or_counterevidence",
    "year_to_year_change_interpretation",
    "synthesis_confidence",
    "synthesis_note",
]


extra_evidence_columns = [
    "synthesis_bucket",
    "synthesis_priority_class",
    "synthesis_order_within_year",
    "exact_text_repeat_count",
    "exact_text_year_count",
    "persistence_candidate",
    "persistence_group_id",
]


evidence_fieldnames = list(
    source_fieldnames
)


for column in extra_evidence_columns:

    if column not in evidence_fieldnames:

        evidence_fieldnames.append(
            column
        )


persistence_fieldnames = [
    "persistence_group_id",
    "occurrence_count",
    "year_count",
    "first_year",
    "last_year",
    "years",
    "strategic_relevance_labels",
    "event_type_labels",
    "market_scope_labels",
    "complementarity_locus_labels",
    "synthesis_buckets",
    "cross_year_label_variation",
    "semantic_unit_ids",
    "representative_text",
    "persistence_interpretation",
    "manual_review_note",
]


# =============================================================================
# SAVE CSV OUTPUTS
# =============================================================================

write_csv(
    YEAR_SUMMARY_FILE,
    year_summary_fieldnames,
    year_summary_rows,
)


write_csv(
    EVIDENCE_PACKET_FILE,
    evidence_fieldnames,
    rows,
)


write_csv(
    EVENT_PACKET_FILE,
    evidence_fieldnames,
    event_packet_rows,
)


write_csv(
    PERSISTENCE_FILE,
    persistence_fieldnames,
    persistence_rows,
)


# =============================================================================
# SUMMARY / MANIFEST
# =============================================================================

summary = {

    "packet_version":
        "v1",

    "source_file":
        SOURCE_FILE.name,

    "source_trajectory_audit":
        "V2.2 FROZEN",

    "market_scope_status":
        "V2.1 FROZEN",

    "complementarity_locus_status":
        "V2.2 FROZEN",

    "trajectory_relevant_rows":
        len(
            rows
        ),

    "event_rows":
        len(
            event_packet_rows
        ),

    "state_rows":
        int(
            observed_relevance_totals[
                "STATE"
            ]
        ),

    "firm_years":
        EXPECTED_YEARS,

    "rows_by_year":
        observed_rows_by_year,

    "market_scope_totals":
        observed_market_scope_totals,

    "complementarity_locus_totals":
        observed_locus_totals,

    "event_type_totals":
        observed_event_type_totals,

    "event_status_totals":
        observed_event_status_totals,

    "synthesis_bucket_totals":
        observed_expected_bucket_totals,

    "cross_year_exact_text_persistence_candidate_groups":
        len(
            persistence_rows
        ),

    "outputs": {
        "firm_year_summary":
            YEAR_SUMMARY_FILE.name,

        "full_evidence_packet":
            EVIDENCE_PACKET_FILE.name,

        "event_packet":
            EVENT_PACKET_FILE.name,

        "persistence_candidates":
            PERSISTENCE_FILE.name,
    },

    "methodological_note": (
        "This packet does not assign a firm-year strategic configuration "
        "by majority vote or by automated scoring. Counts are descriptive "
        "evidence only. Final firm-year configuration must be synthesized "
        "from the sequence and materiality of strategic events, persistent "
        "states, mixed architecture, counterevidence, and longitudinal "
        "continuity or change."
    ),

    "persistence_note": (
        "Exact repeated text across multiple years is treated only as a "
        "persistence-review candidate. Repetition does not automatically "
        "establish strategic persistence, and exact duplicates may require "
        "different interpretation when longitudinal context changes."
    ),

    "new_market_scope_note": (
        "The frozen V2.2 trajectory evidence contains zero MARKET_SCOPE=NEW "
        "observations. No Q3 or Q4 evidence is therefore created artificially."
    ),
}


with SUMMARY_JSON_FILE.open(
    "w",
    encoding="utf-8",
) as file:

    json.dump(
        summary,
        file,
        ensure_ascii=False,
        indent=2,
    )


# =============================================================================
# FINAL REPORT
# =============================================================================

print(
    "\n"
    + "=" * 78
)

print(
    "FIRM-YEAR SYNTHESIS PACKET SUMMARY"
)

print(
    "=" * 78
)


print(
    f"\nTrajectory evidence rows: "
    f"{len(rows):,}"
)

print(
    f"EVENT rows: "
    f"{len(event_packet_rows):,}"
)

print(
    f"STATE rows: "
    f"{observed_relevance_totals['STATE']:,}"
)

print(
    f"Firm-years: "
    f"{len(EXPECTED_YEARS)}"
)

print(
    f"Cross-year exact-text persistence candidate groups: "
    f"{len(persistence_rows):,}"
)


print(
    "\nSynthesis buckets:"
)


for label in [
    "Q1_CURRENT_INTERNAL",
    "Q2_CURRENT_EXTERNAL",
    "CURRENT_MIXED",
    "CURRENT_AMBIGUOUS_LOCUS",
    "CURRENT_NOT_APPLICABLE_LOCUS",
    "AMBIGUOUS_SCOPE",
    "NOT_APPLICABLE_SCOPE",
]:

    print(
        f"{label}: "
        f"{observed_expected_bucket_totals[label]}"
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


for output_path in [
    YEAR_SUMMARY_FILE,
    EVIDENCE_PACKET_FILE,
    EVENT_PACKET_FILE,
    PERSISTENCE_FILE,
    SUMMARY_JSON_FILE,
]:

    print(
        output_path
    )


print(
    "\n"
    + "=" * 78
)

print(
    "FIRM-YEAR TRAJECTORY SYNTHESIS PACKET COMPLETE"
)

print(
    "=" * 78
)


print(
    "\nNo firm-year configuration was automatically assigned."
)

print(
    "No frozen annotation labels were modified."
)

print(
    "No model training was performed."
)

print(
    "STATUS: PASS"
)