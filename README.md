# Beyond Market Expansion
### The Evolution of Amazon’s Digital Ecosystem (2020–2025)

**Farhad Mehrabi** · [Research portfolio](https://fmehrabi.github.io/FARHAD/research/)

Part of a broader research project on digital ecosystems, this exploratory case study examines how a mature ecosystem evolves within established market domains and through relationships with external organizations. AI provides both strategic context and a computational research tool; its causal effect is not estimated.

## Research question

**Do mature digital ecosystems need to enter new markets to evolve, or can they continue to develop within established domains?** This study examines Amazon’s 2020–2025 disclosures during a period of rapid advances in AI.

## Research approach

Annual disclosures were segmented into 1,396 semantic units; 305 were classified as strategically relevant, comprising 88 events and 217 states. The analysis combined **longitudinal content analysis, AI-assisted annotation, targeted review and descriptive sensitivity checks** to examine market scope and capability locus. A **DistilBERT classifier** was separately evaluated for strategic-relevance screening.

![Analytical framework](results/figure_01.png)

## What the study suggests

- **An ecosystem can evolve within established domains.** The disclosures suggest that development can involve strengthening infrastructure, services and relationships already within the ecosystem, rather than necessarily crossing into a new market.
- **Expansion and new-market entry are different.** A company can extend its products, capacity or reach within an existing domain. In this study, no relevant passage was explicitly coded as entry into a new domain under the adopted definitions.
- **Internal capabilities and external participation coexist.** Strategic actions were often described in terms of capabilities controlled by Amazon, while ongoing ecosystem configurations frequently involved external organizations. This suggests a hybrid architecture rather than an exclusively internal or external one.
- **The pattern persists across several descriptive checks.** The contrast between events and states remained visible when exact repeated texts were consolidated and when original capability labels were used. Its interpretation remains sensitive to coding choices and reporting practices.
- **AI is part of the context, not an established cause.** AI-related investments illustrate how capabilities can develop through internal and external activity, but this study does not measure AI’s effect on ecosystem evolution.

![Events and ecosystem states](results/figure_06.png)

Together, these findings are consistent with **ecosystem deepening**: reinforcing and recombining capabilities within established domains. This is a descriptive interpretation, not a tested causal mechanism. A zero new-domain code does not prove that Amazon never entered a new market. Counts refer to disclosure passages rather than independent actions, strategic impact or growth; coding was AI-assisted and not independently blinded. The research report presents the underlying counts, model evaluation and further limitations.

## Research report

[Read the report (PDF)](docs/Beyond%20Market%20Expansion_The%20Evolution%20of%20Amazon%E2%80%99s%20Digital%20Ecosystem.pdf) · [Editable report (Word)](docs/Beyond%20Market%20Expansion_The%20Evolution%20of%20Amazon%E2%80%99s%20Digital%20Ecosystem.docx)

## Reproduce the evidence audit

```bash
python -m pip install -r requirements.txt
python src/reproduce.py
```

The script audits the frozen annotation and archived predictions. The release does not provide all materials needed to reproduce raw-document segmentation, retrain the classifier or perform independent validation. See [methodology and reproducibility notes](docs/methodology.md).

## Research in perspective

**The question:** Can an established digital ecosystem evolve without entering a new market?

**The approach:** Combine longitudinal analysis of corporate disclosures with AI-assisted annotation, targeted review, transformer-based relevance classification and sensitivity checks.

**The insight:** The observed evidence is consistent with **ecosystem deepening**: development within established domains alongside internal capability reinforcement and external participation. This case is descriptive; it does not establish that AI caused the observed pattern or that Amazon never entered a new market.

## Repository contents

| Path | Contents |
| --- | --- |
| `data/` | Frozen annotation workbook |
| `models/` | Archived classifier experiments and predictions |
| `src/` | Evidence audit script |
| `docs/` | Research report and methodology |
| `results/` | Figures, tables and evidence audit outputs |
