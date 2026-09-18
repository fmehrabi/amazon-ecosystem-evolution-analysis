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
    / "firm_year_trajectory_synthesis_v1"
    / "AMZN_firm_year_synthesis_summary_v1.csv"
)

OUTPUT_DIR = (
    PROJECT_ROOT
    / "results"
    / "final_firm_year_synthesis_v1"
)

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True,
)


OUTPUT_FILE = (
    OUTPUT_DIR
    / "AMZN_final_firm_year_synthesis_record_v1.csv"
)


JSON_FILE = (
    OUTPUT_DIR
    / "AMZN_final_firm_year_synthesis_manifest_v1.json"
)


# =============================================================================
# FINAL SYNTHESIS RECORD
#
# This is not generated from majority voting.
# It represents researcher-level trajectory synthesis.
# =============================================================================

FINAL_SYNTHESIS = {

    2020: {

        "configuration":
            "Current-Market Internal-Led Hybrid — Operational Reconfiguration",

        "primary_evidence":
            (
                "Strong current-market orientation with internal capability "
                "development, fulfillment expansion, technology investment, "
                "and operational scaling."
            ),

        "secondary_evidence":
            (
                "Mixed architecture evidence indicates simultaneous reliance "
                "on external ecosystem participants."
            ),

        "major_events":
            (
                "Technology/content investment and fulfillment network "
                "expansion during a major operational scaling period."
            ),

        "persistent_states":
            (
                "Internal infrastructure, fulfillment capabilities, "
                "and platform ecosystem continuity."
            ),

        "counterevidence":
            (
                "External ecosystem relationships exist but do not indicate "
                "a dominant external reconfiguration."
            ),

        "change_from_previous_year":
            "Baseline observation year.",

        "confidence":
            "HIGH",
    },


    2021: {

        "configuration":
            "Current-Market Internal-Led Hybrid — Acquisition-Supported Internalization",

        "primary_evidence":
            (
                "Internal development remains dominant while acquisitions "
                "and capability expansion strengthen existing domains."
            ),

        "secondary_evidence":
            (
                "External relationships increase but remain complementary "
                "to internally controlled capabilities."
            ),

        "major_events":
            (
                "Acquisition activity and continued technology/infrastructure "
                "development."
            ),

        "persistent_states":
            (
                "Fulfillment, AWS, marketplace infrastructure, and platform "
                "capability development."
            ),

        "counterevidence":
            (
                "External ecosystem participation prevents a purely internal "
                "classification."
            ),

        "change_from_previous_year":
            "Internal capability accumulation intensified.",

        "confidence":
            "HIGH",
    },


    2022: {

        "configuration":
            "Current-Market Internal-Led Hybrid — Mixed-Architecture Broadening",

        "primary_evidence":
            (
                "Current-market continuity with increased mixed complementarity "
                "between internal capabilities and ecosystem relationships."
            ),

        "secondary_evidence":
            (
                "Q1 remains dominant, but mixed architecture becomes more "
                "visible."
            ),

        "major_events":
            (
                "Continued technology investment, infrastructure scaling, "
                "and strategic capability expansion."
            ),

        "persistent_states":
            (
                "Platform infrastructure, fulfillment, AWS, and marketplace "
                "systems."
            ),

        "counterevidence":
            (
                "No evidence supports transition toward new market scope."
            ),

        "change_from_previous_year":
            "Architecture becomes more visibly hybrid.",

        "confidence":
            "HIGH",
    },


    2023: {

        "configuration":
            "Current-Market Internal-Led Hybrid — Internal-External Rebalancing",

        "primary_evidence":
            (
                "Internal development remains dominant while external "
                "strategic relationships become more visible."
            ),

        "secondary_evidence":
            (
                "Q2 evidence increases but remains subordinate to Q1."
            ),

        "major_events":
            (
                "Strategic investments, technology infrastructure development, "
                "and ecosystem-oriented initiatives."
            ),

        "persistent_states":
            (
                "Internal platform capabilities combined with external "
                "ecosystem complements."
            ),

        "counterevidence":
            (
                "External relationships do not represent market relocation."
            ),

        "change_from_previous_year":
            "Greater balance between internal and external complements.",

        "confidence":
            "HIGH",
    },


    2024: {

        "configuration":
            "Current-Market Internal-Led Hybrid — Consolidation",

        "primary_evidence":
            (
                "Internal capability deepening continues with stable "
                "current-market orientation."
            ),

        "secondary_evidence":
            (
                "Mixed architecture remains persistent."
            ),

        "major_events":
            (
                "Infrastructure, technology, and AI-related capability "
                "development."
            ),

        "persistent_states":
            (
                "Long-running internal platforms and ecosystem structures."
            ),

        "counterevidence":
            (
                "External complements remain present but secondary."
            ),

        "change_from_previous_year":
            "Trajectory emphasizes consolidation rather than repositioning.",

        "confidence":
            "HIGH",
    },


    2025: {

        "configuration":
            "Current-Market Internal-Led Hybrid — Dual Internal/External Intensification",

        "primary_evidence":
            (
                "Internal AI, infrastructure, and platform development remain "
                "central while external strategic relationships expand."
            ),

        "secondary_evidence":
            (
                "Mixed architecture reaches its strongest expression without "
                "evidence of new market entry."
            ),

        "major_events":
            (
                "AI infrastructure development and ecosystem-oriented "
                "strategic initiatives."
            ),

        "persistent_states":
            (
                "Internal capability base combined with external complements."
            ),

        "counterevidence":
            (
                "No NEW market-scope evidence detected."
            ),

        "change_from_previous_year":
            "Hybrid architecture intensifies.",

        "confidence":
            "HIGH",
    },

}


# =============================================================================
# LOAD SUMMARY FOR VALIDATION
# =============================================================================

with INPUT_FILE.open(
    "r",
    encoding="utf-8-sig",
    newline=""
) as file:

    reader = csv.DictReader(
        file
    )

    summary_rows = list(
        reader
    )


if len(summary_rows) != 6:

    raise AssertionError(
        "Expected six firm-year summary rows."
    )


# =============================================================================
# BUILD FINAL RECORD
# =============================================================================

output_rows = []


for row in summary_rows:

    year = int(
        row["year"]
    )

    synthesis = FINAL_SYNTHESIS[
        year
    ]


    output_rows.append(
        {

            **row,

            "final_configuration":
                synthesis[
                    "configuration"
                ],

            "primary_evidence":
                synthesis[
                    "primary_evidence"
                ],

            "secondary_evidence":
                synthesis[
                    "secondary_evidence"
                ],

            "major_events":
                synthesis[
                    "major_events"
                ],

            "persistent_states":
                synthesis[
                    "persistent_states"
                ],

            "counterevidence":
                synthesis[
                    "counterevidence"
                ],

            "change_from_previous_year":
                synthesis[
                    "change_from_previous_year"
                ],

            "synthesis_confidence":
                synthesis[
                    "confidence"
                ],

        }
    )


# =============================================================================
# SAVE CSV
# =============================================================================

fieldnames = list(
    output_rows[0].keys()
)


with OUTPUT_FILE.open(
    "w",
    encoding="utf-8-sig",
    newline=""
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames,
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

    "years":
        [
            2020,
            2021,
            2022,
            2023,
            2024,
            2025,
        ],

    "method":
        (
            "Researcher-level longitudinal synthesis based on frozen "
            "trajectory evidence. Configuration assignment was not based "
            "on majority voting."
        ),

    "records_created":
        len(
            output_rows
        ),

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

print("=" * 78)
print("FINAL FIRM-YEAR SYNTHESIS RECORD")
print("=" * 78)

print(
    f"\nRecords created: {len(output_rows)}"
)

print(
    "\nYears:"
)

for row in output_rows:

    print(
        row["year"],
        "->",
        row["final_configuration"]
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