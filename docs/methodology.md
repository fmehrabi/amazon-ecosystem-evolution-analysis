# Methodology and reproducibility

## Scope and design

This exploratory longitudinal case study is a component of a wider research programme on ecosystem evolution. The question is how a mature digital ecosystem evolves over time through changes in market scope and complementarity architecture. The observation window is 2020–2025; Amazon's annual strategic disclosures are the source. AI is a strategic context, and AI-assisted NLP is a methodological component. The study does not estimate AI's causal effect or measure corporate growth.

## Evidence construction

The frozen annotation workbook is the input to this release. It contains 1,396 semantic units and three sheets: Annotation, MarketScopeAdjudication (62 records), and ComplementarityAdjudication (114 records). The latter records preserve targeted review and adjudication rather than independent inter-rater validation. Only EVENT and STATE (305 units) enter the trajectory evidence audit.

| Dimension | Categories |
| --- | --- |
| Strategic relevance | EVENT (strategic action), STATE (strategic condition), CONTEXT, IRRELEVANT |
| Market scope | CURRENT, NEW, AMBIGUOUS, NOT_APPLICABLE |
| Complementarity locus | INTERNAL, EXTERNAL, MIXED, AMBIGUOUS, NOT_APPLICABLE |

An evidence unit may describe multiple actions or a continuing state; it is not necessarily a unique strategic decision. The scope is relative to the study's coding framework and market-domain baseline. Ambiguous units remain explicit; they are not silently assigned to an established or new market. Internally controlled capabilities and external complements are distinguished, with mixed architecture permitted. Only clear internal/external × current/new pairs map to the four theoretical quadrants. Other cases remain unresolved in that particular derived field.

The audit retains repeated disclosures across years. Normalized exact-text groups spanning at least two years are diagnostic persistence candidates; repetition alone does not demonstrate strategic persistence. This differs from the classifier dataset, where the original experiment used duplicate controls intended to limit leakage. The precise split construction and similarity calculation cannot be rerun from this release.

## Machine learning

The archived experiments document class-weighted DistilBERT (`distilbert-base-uncased`) sequence classification for strategic relevance (EVENT, STATE, CONTEXT, IRRELEVANT). The descriptive trajectory analysis instead uses the frozen, AI-assisted adjudicated annotations. The classifier is not a validated classifier of market scope or complementarity locus.

| Experiment | Reported training period and size | Evaluation | Accuracy | Macro-F1 |
| --- | --- | --- | ---: | ---: |
| Development | 2020–2023; 509 | 2024; 70 | 94.29% | 0.9395 |
| Final | 2020–2024; 579 | 2025; 79 | 92.41% | 0.8891 |

The final training metadata reports 5 epochs, maximum token length 320, learning rate 2e-5, batch size 8, class weights and seed 20260918. The development archive reports 8 epochs with a best validation checkpoint at epoch 5. Its strict novelty analysis reports macro-F1 of 0.9225 on 37 rows below a 0.95 similarity threshold and 0.8528 on 25 rows below 0.90; these are archived values, not independently reconstructed because the similarity inputs are missing.

The replay checks that all 149 archived validation/test prediction rows match the annotation corpus by semantic ID, year, exact text and reference label. It recomputes accuracy, macro/weighted F1, per-class results, and complete confusion matrices from the prediction CSVs. The archived 2025 confusion-matrix CSV is missing the predicted CONTEXT column; the regenerated matrix includes all four classes. The 2025 EVENT class has only eight reference rows and F1 = 0.706, illustrating the limits of aggregate scores.

The original ZIPs are experiment artifacts, not inference-ready checkpoints: they contain tokenizers, model configuration, logs and predictions, but no model weights. Training scripts, the exact training rows, and raw corpus construction are absent. Do not equate archived prediction auditing with model retraining, fresh inference, or proof of leak-free evaluation. Training/test split isolation is documented in the archived metadata, not independently proven here. No binary training-argument object is deserialized by the audit.

## Outputs and interpretation

Run `python src/reproduce.py` from the repository root, or set `--output PATH` for a separate output directory. The script replays the final evidence counts, annual summaries, scope × locus distribution, repeat candidates, and prediction metrics. It includes integrity checks on corpus size, unique IDs, year coverage, category totals, adjudication record counts, prediction alignment and archived headline metrics.

The qualitative interpretation is descriptive: an internal-led hybrid deepening pattern with selective external complement integration. Existing-market evidence dominates the classified market-scope records, but 11 ambiguous and 87 not-applicable units limit interpretation of the zero NEW count. The data contain a combined disclosure mentioning One Medical and Anthropic that was coded ambiguous; the absence of an explicit NEW label cannot establish that no entry occurred. Internal evidence frequency is not a financial or strategic impact measure. Annual reports may omit, repeat, or selectively emphasize strategic activity. Findings from one company do not establish a general causal theory.

## Data lineage and release boundaries

The annotation workbook and both archived experiments are byte-preserved from the original repository snapshot. Generated outputs replace duplicated or ambiguously named tables. The prior snapshot and original scripts remain recoverable in the source Git history. This release intentionally excludes the research manuscript and temporary files from its proposed working tree; this is not historical erasure and does not change past public access. No new unpublished source documents or trained model weights have been added.

The original reports, pre-2020 baseline review material, initial segmentation/coding pipeline, training data and model checkpoints are not shipped. The replay starts after adjudication. This repository does not claim end-to-end reproducibility or an independent validation of coding decisions. Original corporate disclosures retain their respective rights; the project does not assert a license for third-party source text.

Source snapshot commit: `8788b0cc0bc8a35adb5b80cb171a47cccebde77e`.
