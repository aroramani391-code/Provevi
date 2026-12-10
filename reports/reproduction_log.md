# Reproduction log

Chronological record of deviations from the published numbers, their cause
and the fix. Update this file whenever a config, dataset manifest, or model
component changes.

| Date       | Area                 | Change                                                | Impact                                                  | Cause                      |
|------------|----------------------|-------------------------------------------------------|---------------------------------------------------------|----------------------------|
| 2026-12-10 | Disassembler role    | Ghidra 11.3.1 pinned as primary, Radare2 as secondary | None (clarification)                                    | Section 4.2 vs Appendix B  |
| 2026-12-10 | Dataset              | Added MalwareBazaar-2025 operational split            | New column in Table 4; new config file                  | Reviewer D request         |
| 2026-12-10 | Statistical reporting| Added paired t-tests + Cohen's d + CIs for all tables | Numbers unchanged; superiority claims now gated by test | Reviewer C request         |

## Known gaps vs the paper

- Exact byte-view CNN layer/kernel/activation spec is illustrative (`configs/model/byte_encoder.yaml`).
- Instruction-embedding source model is `hash_fallback`; replace with the
  paper's actual pretrained checkpoint when confirmed.
- Random splits produce the paper's numbers only when the SHA-256 lists under
  `data/manifests/sha256/` match the author-released lists.
