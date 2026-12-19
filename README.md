# Beyond Expansion
### Amazon’s Ecosystem Evolution in the Age of AI (2020–2025)

**Farhad Mehrabi** · [Research portfolio](https://fmehrabi.github.io/FARHAD/research/)

Part of a broader research project on digital ecosystem evolution, this exploratory longitudinal case study examines whether mature ecosystems evolve through market expansion or through the deepening and recombination of existing capabilities. AI is a strategic context and a computational research tool, not an identified causal driver.

## Research approach

Annual strategic disclosures were segmented into 1,396 semantic units and coded using a structured evidence framework. The study combined NLP, class-weighted DistilBERT text classification, AI-assisted annotation and targeted adjudication, descriptive analysis, and longitudinal evidence synthesis. The final adjudicated corpus contains 305 trajectory-relevant units (88 EVENT, 217 STATE).

The classifier's archived development validation (2024; n=70) achieved macro-F1 of 0.940. The final temporal test (2025; n=79), following reported training on 2020–2024, achieved accuracy of 92.4% and macro-F1 of 0.889. These metrics were independently recalculated from archived predictions; model weights and training inputs/scripts are not included.

## Key findings

- **Market scope:** 207 existing-market units, 0 explicitly new-market units, 11 ambiguous and 87 not applicable.
- **Complementarity locus:** 111 internal, 80 mixed, 54 external, 13 ambiguous and 47 not applicable.
- **Longitudinal patterns:** 56 exact-text repeat groups across years are candidates for persistence, not proof of persistent strategic action.

The evidence is consistent with ecosystem deepening and selective integration of external complements. Counts are disclosure frequencies, not measures of strategic importance, and do not establish that Amazon never entered new markets or that AI caused its trajectory.

## Reproduce the evidence audit

Python 3.12:

```bash
python -m pip install -r requirements.txt
python src/reproduce.py
```

This replays the frozen annotation and audits archived classifier predictions. Full raw-document processing, independent coding validation, model retraining, and fresh model inference are outside the reproducible scope of this release.

| Directory | Contents |
| --- | --- |
| `data/` | Frozen annotation workbook |
| `models/` | Archived classifier experiments and predictions |
| `src/` | Portable audit script |
| `results/` | Regenerated evidence tables and model metrics |
| `docs/` | Methodology and limitations |

See [methodology and reproducibility notes](docs/methodology.md) for definitions, data lineage, and limitations.
