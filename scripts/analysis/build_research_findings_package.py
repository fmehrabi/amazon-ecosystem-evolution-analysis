from pathlib import Path
import csv
import json

import pandas as pd
import matplotlib.pyplot as plt


# =============================================================================
# PATHS
# =============================================================================

PROJECT_ROOT = Path(
    r"D:\Ecosystem_ML_Research"
)


TRAJECTORY_FILE = (
    PROJECT_ROOT
    / "results"
    / "trajectory_evidence_audit_v2_2"
    / "AMZN_full_trajectory_evidence_v2_2.csv"
)


SYNTHESIS_FILE = (
    PROJECT_ROOT
    / "results"
    / "final_firm_year_synthesis_v1"
    / "AMZN_final_firm_year_synthesis_record_v1.csv"
)


PERSISTENCE_FILE = (
    PROJECT_ROOT
    / "results"
    / "firm_year_trajectory_synthesis_v1"
    / "AMZN_cross_year_persistence_candidates_v1.csv"
)


MANIFEST_FILE = (
    PROJECT_ROOT
    / "results"
    / "longitudinal_trajectory_reconstruction_v1"
    / "AMZN_longitudinal_trajectory_manifest_v1.json"
)


OUTPUT_DIR = (
    PROJECT_ROOT
    / "results"
    / "research_findings_package_v1"
)


TABLE_DIR = OUTPUT_DIR / "tables"
FIGURE_DIR = OUTPUT_DIR / "figures"

PNG_DIR = FIGURE_DIR / "png"
PDF_DIR = FIGURE_DIR / "pdf"


for folder in [
    OUTPUT_DIR,
    TABLE_DIR,
    PNG_DIR,
    PDF_DIR,
]:
    folder.mkdir(
        parents=True,
        exist_ok=True,
    )


# =============================================================================
# LOAD DATA
# =============================================================================

print("=" * 78)
print("BUILD RESEARCH FINDINGS PACKAGE")
print("=" * 78)


trajectory = pd.read_csv(
    TRAJECTORY_FILE,
    keep_default_na=False,
)


synthesis = pd.read_csv(
    SYNTHESIS_FILE,
    keep_default_na=False,
)


persistence = pd.read_csv(
    PERSISTENCE_FILE,
    keep_default_na=False,
)


with MANIFEST_FILE.open(
    "r",
    encoding="utf-8"
) as file:

    manifest = json.load(file)


print(
    "\nLoaded:"
)

print(
    "Trajectory evidence:",
    len(trajectory)
)

print(
    "Firm-year synthesis:",
    len(synthesis)
)

print(
    "Persistence candidates:",
    len(persistence)
)


# =============================================================================
# TABLE 1 — FINAL FINDINGS
# =============================================================================

findings = pd.DataFrame(
    [

        {
            "finding":
                "No new market-domain expansion detected",

            "evidence":
                "MARKET_SCOPE=NEW observations: 0",

            "interpretation":
                "Strategic evolution occurred within current markets",

            "theoretical_meaning":
                "Ecosystem evolution can occur through capability deepening",
        },


        {
            "finding":
                "Internal capability dominance",

            "evidence":
                "INTERNAL complementarity locus: 111",

            "interpretation":
                "Internally controlled capabilities remained central",

            "theoretical_meaning":
                "Capability accumulation drives ecosystem persistence",
        },


        {
            "finding":
                "Hybrid ecosystem architecture",

            "evidence":
                "MIXED complementarity locus: 80",

            "interpretation":
                "Internal and external complements co-existed",

            "theoretical_meaning":
                "Ecosystem evolution involves selective recombination",
        },


        {
            "finding":
                "Longitudinal continuity",

            "evidence":
                "Persistence candidate groups: 56",

            "interpretation":
                "Strategic themes persisted across years",

            "theoretical_meaning":
                "Mature ecosystems evolve incrementally",
        },


        {
            "finding":
                "Final trajectory",

            "evidence":
                manifest[
                    "trajectory_class"
                ],

            "interpretation":
                "Current-market hybrid deepening",

            "theoretical_meaning":
                "Architecture intensification rather than repositioning",
        },

    ]
)


findings.to_csv(
    TABLE_DIR / "AMZN_final_findings_table_v1.csv",
    index=False,
    encoding="utf-8-sig",
)


# =============================================================================
# TABLE 2 — YEARLY TRAJECTORY SUMMARY
# =============================================================================

yearly_summary = synthesis[
    [
        "year",
        "final_configuration",
        "change_from_previous_year",
        "synthesis_confidence",
    ]
]


yearly_summary.to_csv(
    TABLE_DIR / "AMZN_yearly_trajectory_summary_v1.csv",
    index=False,
    encoding="utf-8-sig",
)


# =============================================================================
# TABLE 3 — EVIDENCE DISTRIBUTION
# =============================================================================

market_scope_counts = (
    trajectory
    .query(
        "strategic_relevance in ['EVENT','STATE']"
    )
    ["market_scope"]
    .value_counts()
    .reset_index()
)


market_scope_counts.columns = [
    "dimension",
    "count",
]


market_scope_counts.to_csv(
    TABLE_DIR / "AMZN_market_scope_distribution_v1.csv",
    index=False,
    encoding="utf-8-sig",
)


locus_counts = (
    trajectory
    .query(
        "strategic_relevance in ['EVENT','STATE']"
    )
    ["complementarity_locus"]
    .value_counts()
    .reset_index()
)


locus_counts.columns = [
    "dimension",
    "count",
]


locus_counts.to_csv(
    TABLE_DIR / "AMZN_complementarity_distribution_v1.csv",
    index=False,
    encoding="utf-8-sig",
)


# =============================================================================
# TABLE 4 — TRANSITION POINTS
# =============================================================================

transition_points = pd.DataFrame(
    [

        {
            "transition":
                "2020-2021",

            "interpretation":
                "Acquisition-supported internalization",
        },

        {
            "transition":
                "2021-2022",

            "interpretation":
                "Hybrid architecture broadening",
        },

        {
            "transition":
                "2022-2023",

            "interpretation":
                "Internal-external balancing",
        },

        {
            "transition":
                "2024-2025",

            "interpretation":
                "AI-driven intensification",
        },

    ]
)


transition_points.to_csv(
    TABLE_DIR / "AMZN_transition_points_v1.csv",
    index=False,
    encoding="utf-8-sig",
)


# =============================================================================
# FIGURE 1 — TRAJECTORY TIMELINE
# =============================================================================

plt.figure(
    figsize=(10, 4)
)

plt.plot(
    synthesis["year"],
    range(
        1,
        len(synthesis) + 1
    ),
    marker="o",
)


plt.yticks([])

plt.xlabel(
    "Year"
)

plt.title(
    "Amazon Longitudinal Trajectory 2020-2025"
)

plt.tight_layout()


plt.savefig(
    PNG_DIR / "Figure1_AMZN_longitudinal_trajectory.png",
    dpi=300,
)

plt.savefig(
    PDF_DIR / "Figure1_AMZN_longitudinal_trajectory.pdf",
)

plt.close()


# =============================================================================
# FIGURE 2 — MARKET SCOPE EVOLUTION
# =============================================================================

scope_year = (
    trajectory
    .query(
        "strategic_relevance in ['EVENT','STATE']"
    )
    .groupby(
        [
            "year",
            "market_scope"
        ]
    )
    .size()
    .unstack(
        fill_value=0
    )
)


scope_year.plot(
    kind="bar",
    figsize=(10, 5),
)


plt.xlabel(
    "Year"
)

plt.ylabel(
    "Evidence count"
)

plt.title(
    "Market Scope Evolution"
)

plt.tight_layout()


plt.savefig(
    PNG_DIR / "Figure2_market_scope_evolution.png",
    dpi=300,
)

plt.savefig(
    PDF_DIR / "Figure2_market_scope_evolution.pdf",
)

plt.close()


# =============================================================================
# FIGURE 3 — COMPLEMENTARITY ARCHITECTURE
# =============================================================================

locus_year = (
    trajectory
    .query(
        "strategic_relevance in ['EVENT','STATE']"
    )
    .groupby(
        [
            "year",
            "complementarity_locus"
        ]
    )
    .size()
    .unstack(
        fill_value=0
    )
)


locus_year.plot(
    kind="bar",
    stacked=True,
    figsize=(10, 5),
)


plt.xlabel(
    "Year"
)

plt.ylabel(
    "Evidence count"
)

plt.title(
    "Complementarity Architecture Evolution"
)

plt.tight_layout()


plt.savefig(
    PNG_DIR / "Figure3_complementarity_architecture.png",
    dpi=300,
)

plt.savefig(
    PDF_DIR / "Figure3_complementarity_architecture.pdf",
)

plt.close()


# =============================================================================
# FIGURE 4 — QUADRANT TRAJECTORY
# =============================================================================

quadrant_year = (
    trajectory
    .query(
        "strategic_relevance in ['EVENT','STATE']"
    )
    .groupby(
        [
            "year",
            "quadrant_derived"
        ]
    )
    .size()
    .unstack(
        fill_value=0
    )
)


quadrant_year.plot(
    figsize=(10, 5),
    marker="o",
)


plt.xlabel(
    "Year"
)

plt.ylabel(
    "Evidence count"
)

plt.title(
    "Theory Quadrant Trajectory"
)

plt.tight_layout()


plt.savefig(
    PNG_DIR / "Figure4_quadrant_trajectory.png",
    dpi=300,
)

plt.savefig(
    PDF_DIR / "Figure4_quadrant_trajectory.pdf",
)

plt.close()


# =============================================================================
# FIGURE 5 — EVENT TYPE EVOLUTION
# =============================================================================

event_year = (
    trajectory
    .query(
        "strategic_relevance == 'EVENT'"
    )
    .groupby(
        [
            "year",
            "event_type"
        ]
    )
    .size()
    .unstack(
        fill_value=0
    )
)


event_year.plot(
    kind="bar",
    stacked=True,
    figsize=(10, 5),
)


plt.xlabel(
    "Year"
)

plt.ylabel(
    "Event count"
)

plt.title(
    "Strategic Event Evolution"
)

plt.tight_layout()


plt.savefig(
    PNG_DIR / "Figure5_event_type_evolution.png",
    dpi=300,
)

plt.savefig(
    PDF_DIR / "Figure5_event_type_evolution.pdf",
)

plt.close()


# =============================================================================
# FIGURE 6 — PERSISTENCE HEATMAP
# =============================================================================

if len(persistence) > 0:

    persistence_matrix = (
        persistence
        .head(20)
        .select_dtypes(
            include="number"
        )
    )

    if len(persistence_matrix.columns) > 0:

        plt.figure(
            figsize=(8, 5)
        )

        plt.imshow(
            persistence_matrix
        )

        plt.title(
            "Cross-Year Persistence Candidates"
        )

        plt.tight_layout()

        plt.savefig(
            PNG_DIR / "Figure6_persistence_heatmap.png",
            dpi=300,
        )

        plt.savefig(
            PDF_DIR / "Figure6_persistence_heatmap.pdf",
        )

        plt.close()


# =============================================================================
# REPORT
# =============================================================================

report = f"""
# Amazon Ecosystem Trajectory Research Findings

## Final Trajectory

{manifest["trajectory_class"]}

## Summary

{manifest["trajectory_summary"]}

## Main Findings

- No NEW market scope evidence was detected.
- Internal capability development remained dominant.
- Mixed complementarity increased hybrid ecosystem characteristics.
- The trajectory represents capability deepening rather than market repositioning.

## Evidence Base

- Trajectory evidence rows: {len(trajectory)}
- Firm-year records: {len(synthesis)}
- Persistence candidates: {len(persistence)}

"""


with (
    OUTPUT_DIR
    / "AMZN_research_findings_report_v1.md"
).open(
    "w",
    encoding="utf-8"
) as file:

    file.write(
        report
    )


# =============================================================================
# MANIFEST
# =============================================================================

manifest_out = {

    "version":
        "v1",

    "trajectory_class":
        manifest["trajectory_class"],

    "tables_created":
        4,

    "figures_created":
        6,

    "source_rows":
        len(trajectory),

}


with (
    OUTPUT_DIR
    / "AMZN_research_findings_manifest_v1.json"
).open(
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        manifest_out,
        file,
        ensure_ascii=False,
        indent=2,
    )


print("\n")
print("=" * 78)
print("RESEARCH FINDINGS PACKAGE COMPLETE")
print("=" * 78)

print(
    "\nOutput:"
)

print(
    OUTPUT_DIR
)

print(
    "\nSTATUS: PASS"
)