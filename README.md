# Beyond Market Expansion
### The Evolution of Amazon’s Digital Ecosystem (2020–2025)

**Farhad Mehrabi** · [Research portfolio](https://fmehrabi.github.io/FARHAD/research/)

Part of a broader research project on digital ecosystems, this exploratory case study examines how a mature ecosystem evolves within established market domains and through relationships with external organizations. AI provides both strategic context and a computational research tool; its causal effect is not estimated.

## Research approach

Amazon’s annual disclosures were segmented into 1,396 semantic units. A structured framework was used to examine market scope and capability locus, combining AI-assisted annotation and targeted review with descriptive and longitudinal analysis. The final corpus contains 305 relevant units: 88 strategic events and 217 ongoing states. A DistilBERT classifier was evaluated separately for strategic-relevance screening.

![Analytical framework](results/figure_01.png)

## Main findings

- **Market scope:** 207 of 305 relevant units concerned existing domains; 11 were ambiguous, 87 were not applicable, and none received an explicit new-domain code under the adopted definitions.
- **Events and states:** 60 of 88 event units (68.2%) were coded internal. Of 217 state units, 125 (57.6%) were coded mixed or external.
- **Alternative counts:** After consolidating exact repeated texts, 38 of 49 distinct event texts were internal, and 63 of 95 distinct state texts were mixed or external.
- **Model evaluation:** On the 2025 temporal test set (n=79), the relevance classifier achieved 92.4% accuracy and 0.889 macro-F1. Event recall was 0.750 (6 of 8 reference events).

![Events and ecosystem states](results/figure_06.png)

The observations are consistent with an interpretation of **ecosystem deepening**: internal capability reinforcement alongside external participation in established domains. This is a descriptive interpretation, not a tested causal mechanism. A zero new-domain code is not proof that Amazon never entered a new market. Counts describe disclosure passages rather than independent actions, strategic impact, or growth; AI’s effect on evolution is not measured. Coding was AI-assisted and not independently blinded.

## Research report

[Read the report (PDF)](docs/Beyond%20Market%20Expansion_The%20Evolution%20of%20Amazon%E2%80%99s%20Digital%20Ecosystem.pdf) · [Editable report (Word)](docs/Beyond%20Market%20Expansion_The%20Evolution%20of%20Amazon%E2%80%99s%20Digital%20Ecosystem.docx)

## Reproduce the evidence audit

```bash
python -m pip install -r requirements.txt
python src/reproduce.py
```

The script audits the frozen annotation and archived predictions. The release does not provide all materials needed to reproduce raw-document segmentation, retrain the classifier or perform independent validation. See [methodology and reproducibility notes](docs/methodology.md).

## Repository contents

| Path | Contents |
| --- | --- |
| `data/` | Frozen annotation workbook |
| `models/` | Archived classifier experiments and predictions |
| `src/` and `results/` | Audit script and generated outputs |
| `docs/` | Research report and methodology |
| `results/` | Figures, tables and evidence audit outputs |
