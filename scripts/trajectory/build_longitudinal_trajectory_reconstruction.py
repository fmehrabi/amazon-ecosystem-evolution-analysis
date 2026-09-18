from pathlib import Path
import csv
import json


# =============================================================================
# PATHS
# =============================================================================

PROJECT_ROOT = Path(
    r"D:\Ecosystem_ML_Research"
)

INPUT_FILE = (
    PROJECT_ROOT
    / "results"
    / "final_firm_year_synthesis_v1"
    / "AMZN_final_firm_year_synthesis_record_v1.csv"
)

OUTPUT_DIR = (
    PROJECT_ROOT
    / "results"
    / "longitudinal_trajectory_reconstruction_v1"
)

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True,
)


OUTPUT_FILE = (
    OUTPUT_DIR
    / "AMZN_longitudinal_trajectory_reconstruction_v1.csv"
)

JSON_FILE = (
    OUTPUT_DIR
    / "AMZN_longitudinal_trajectory_manifest_v1.json"
)


# =============================================================================
# TRAJECTORY INTERPRETATION
# =============================================================================

TRAJECTORY_RECORD = {

    "overall_trajectory_class":
        (
            "Current-Market Internal-Led Hybrid Deepening "
            "with Selective External Complement Integration"
        ),

    "trajectory_summary":
        (
            "Amazon maintained a continuity-dominant trajectory from "
            "2020 to 2025. The evidence indicates persistent development "
            "of internally controlled capabilities within existing markets, "
            "combined with selective external complements. The dominant "
            "pattern is capability deepening and architectural recombination "
            "rather than movement into new market domains."
        ),

    "market_scope_finding":
        (
            "No MARKET_SCOPE=NEW evidence was identified in the frozen "
            "trajectory corpus. Strategic evolution occurred within "
            "current-market domains."
        ),

    "dominant_architecture":
        (
            "Internal capability development remained the dominant "
            "architectural locus, while mixed and external complements "
            "supported ecosystem expansion."
        ),

    "major_transition_pattern":
        (
            "The main longitudinal change was increasing hybridization "
            "of internal capabilities and external complements rather than "
            "strategic repositioning into a different market scope."
        ),

    "final_research_interpretation":
        (
            "Amazon's ecosystem trajectory represents cumulative capability "
            "deepening: internal infrastructure, technology, and platform "
            "assets were repeatedly reinforced while external relationships "
            "were selectively integrated."
        ),
}


# =============================================================================
# TRANSITION POINTS
# =============================================================================

TRANSITION_POINTS = {

    2020:
        (
            "Baseline operational reconfiguration. "
            "Internal scaling and infrastructure reinforcement."
        ),

    2021:
        (
            "Acquisition-supported internalization. "
            "Strategic acquisitions complemented existing capabilities."
        ),

    2022:
        (
            "Hybrid architecture broadening. "
            "Internal development continued while mixed complements increased."
        ),

    2023:
        (
            "Internal-external balancing. "
            "External complements became more visible without changing "
            "the dominant internal orientation."
        ),

    2024:
        (
            "Consolidation phase. "
            "Accumulated capabilities were reinforced."
        ),

    2025:
        (
            "AI-driven intensification. "
            "Internal AI capabilities and external complements expanded "
            "simultaneously."
        ),
}


# =============================================================================
# LOAD INPUT
# =============================================================================

print("=" * 78)
print("LONGITUDINAL TRAJECTORY RECONSTRUCTION")
print("=" * 78)


with INPUT_FILE.open(
    "r",
    encoding="utf-8-sig",
    newline=""
) as file:

    reader = csv.DictReader(
        file
    )

    rows = list(
        reader
    )


if len(rows) != 6:

    raise AssertionError(
        "Expected six firm-year synthesis records."
    )


# =============================================================================
# BUILD YEAR TRAJECTORY TABLE
# =============================================================================

output_rows = []


for row in rows:

    year = int(
        row["year"]
    )


    output_rows.append(
        {

            "year":
                year,

            "final_configuration":
                row[
                    "final_configuration"
                ],

            "trajectory_phase":
                TRANSITION_POINTS[
                    year
                ],

            "event_count":
                row[
                    "event_count"
                ],

            "state_count":
                row[
                    "state_count"
                ],

            "q1_current_internal_count":
                row[
                    "q1_current_internal_count"
                ],

            "q2_current_external_count":
                row[
                    "q2_current_external_count"
                ],

            "current_mixed_count":
                row[
                    "current_mixed_count"
                ],

            "major_events":
                row[
                    "major_events"
                ],

            "persistent_states":
                row[
                    "persistent_states"
                ],

            "change_from_previous_year":
                row[
                    "change_from_previous_year"
                ],

            "yearly_interpretation":
                TRANSITION_POINTS[
                    year
                ],

        }
    )


# =============================================================================
# SAVE CSV
# =============================================================================

with OUTPUT_FILE.open(
    "w",
    encoding="utf-8-sig",
    newline=""
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=list(
            output_rows[0].keys()
        ),
    )

    writer.writeheader()

    writer.writerows(
        output_rows
    )


# =============================================================================
# SAVE MANIFEST
# =============================================================================

manifest = {

    "version":
        "v1",

    "source":
        INPUT_FILE.name,

    "trajectory_class":
        TRAJECTORY_RECORD[
            "overall_trajectory_class"
        ],

    "trajectory_summary":
        TRAJECTORY_RECORD[
            "trajectory_summary"
        ],

    "market_scope_finding":
        TRAJECTORY_RECORD[
            "market_scope_finding"
        ],

    "dominant_architecture":
        TRAJECTORY_RECORD[
            "dominant_architecture"
        ],

    "major_transition_pattern":
        TRAJECTORY_RECORD[
            "major_transition_pattern"
        ],

    "final_research_interpretation":
        TRAJECTORY_RECORD[
            "final_research_interpretation"
        ],

    "years":
        [
            2020,
            2021,
            2022,
            2023,
            2024,
            2025,
        ],

}


with JSON_FILE.open(
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        manifest,
        file,
        ensure_ascii=False,
        indent=2,
    )


# =============================================================================
# REPORT
# =============================================================================

print(
    "\nTrajectory years reconstructed:",
    len(output_rows)
)


print(
    "\nOverall trajectory:"
)

print(
    TRAJECTORY_RECORD[
        "overall_trajectory_class"
    ]
)


print(
    "\nSaved:"
)

print(
    OUTPUT_FILE
)

print(
    JSON_FILE
)


print(
    "\nSTATUS: PASS"
)