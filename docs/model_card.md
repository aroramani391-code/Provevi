# Model card

## Model

**ProvEvi (illustrative scaffold).** Dual-view (byte CNN + GIN) with
provenance-aligned contrastive learning, cautious evidential fusion within
each region, hierarchical aggregation across functions, and conformal
abstention at the file level.

- Byte encoder: CNN → 128-D region vector (exact layer spec pending).
- Graph encoder: 4-layer GIN (hidden 128) → 128-D region vector.
- Fusion: cautious conjunctive within region; Dempster across functions.
- Calibration: split conformal; γ₀ = −4.18, γ₁ = 7.63 (frozen).

## Intended use

- Research on multi-modal malware detection.
- Benchmarking against DSMalConv, MalConv2, MAGIC, MCBG, MIRACLE.
- Analysis of localisation and conformal abstention under drift.

## Out-of-scope use

- **Not** a deployment anti-malware engine. The scaffold publishes **no**
  weights and no evaluated numbers for live deployments.
- Not suitable for identifying individuals, attributing authorship, or
  making decisions with legal consequences.

## Metrics (illustrative, from the revised paper)

| Protocol | ACC (%) | ECE | Localisation macro AP |
|---|---|---|---|
| BODMAS random | 99.61 ± 0.09 | 0.0182 | 0.575 (CI [0.552, 0.598]) |
| BODMAS temporal | 95.86 ± 0.21 | 0.0182 | — |
| MOTIF family hold-out | 89.27 ± 0.34 | — | — |
| MalwareBazaar-2025 operational | 88.04 ± 0.38 | — | — |

### Three distinct quantities reported

1. **Coverage of the acceptance decision** — Table 5 columns Cov. α=…
2. **Selective classification accuracy** — accuracy on the retained 90 %.
3. **Overall classification accuracy** — accuracy on the entire test set.

Quantity (i) is guaranteed by P3 under exchangeability. Temporal and
family-holdout coverage are empirical because exchangeability does not hold
under drift.

## Known limitations

- Packer re-wrap and normalised semantic-NOP are the weakest localisation
  classes; most of their regions are recovery-perturbed.
- Adaptive white-box attacks that minimise κ(r) directly raise ASR to
  ≈ 48 % (Table 8(c)).
- Hierarchical Dempster at the function level under-weights shared-code
  files (Section 6.11).

## Ethical considerations

- Trained to classify malware; false negatives have operational cost that
  this scaffold does **not** control for. Do not use predictions as the
  sole basis for blocking or removing software.
- Dataset labels may themselves be biased by the labellers (AV consensus,
  threat-intelligence vendors). AVclass2 labels on MalwareBazaar in
  particular reflect which engines a given sample was submitted to.

## Contact

See `CITATION.cff` for author contact details.
