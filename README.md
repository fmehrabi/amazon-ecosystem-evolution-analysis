# Beyond Market Expansion
### The Evolution of Amazon’s Digital Ecosystem (2020–2025)

**Farhad Mehrabi** · [Research portfolio](https://fmehrabi.github.io/FARHAD/research/)

Part of a broader research project on digital ecosystem evolution, this exploratory longitudinal case study examines Amazon’s strategic development between 2020 and 2025, a period characterized by rapid advances in artificial intelligence and digital technologies.

## Research question

**Do mature digital ecosystems need to enter new markets to evolve, or can they continue to develop within established domains?**

## Research approach

Annual disclosures were segmented into 1,396 semantic units, of which 305 were classified as strategically relevant (88 events and 217 states). The research combined:

- Longitudinal content analysis of corporate disclosures
- AI-assisted semantic annotation and targeted review of market scope and capability locus
- Transformer-based text classification using **DistilBERT**, evaluated separately for strategic-relevance screening
- Descriptive sensitivity analysis and longitudinal evidence synthesis

![Analytical framework](results/figure_01.png)

## Research insights and strategic implications

**1. Ecosystem evolution beyond market expansion.** The evidence suggests that the evolution of Amazon’s digital ecosystem was largely oriented towards strengthening and extending its existing domains. A mature ecosystem can evolve through the development of services, infrastructure, technological capabilities, and existing relationships without necessarily crossing into new market domains. This pattern provides a basis for conceptualizing ecosystem evolution through *ecosystem deepening*.

**2. Internal capabilities and external complementarity.** A distinctive finding is the difference between strategic actions and ongoing ecosystem configurations. While reported strategic actions were predominantly associated with internal capabilities, descriptions of established ecosystem configurations frequently involved external participants. This pattern is consistent with a hybrid model of ecosystem evolution in which the reinforcement of internally controlled capabilities coexists with access to complementary external resources and expertise.

![Capability locus across strategic events and ecosystem states](results/figure_06.png)

**3. Strategic continuity over time.** These patterns remained relatively consistent across the six-year observation period. The evidence points towards the continued reinforcement and reconfiguration of an established ecosystem architecture rather than distinct annual shifts in strategic direction.

Together, these insights suggest that understanding the evolution of mature digital ecosystems requires attention not only to changes in market boundaries but also to changes in capabilities and relationships within those boundaries.

![Conceptual interpretation of internal-led hybrid ecosystem deepening](results/figure_13.png)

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
| `src/` | Evidence audit script |
| `docs/` | Research report and methodology |
| `results/` | Figures, tables and evidence audit outputs |
