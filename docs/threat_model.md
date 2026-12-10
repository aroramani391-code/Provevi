# Threat model

## Adversary tiers

| Tier | Knowledge | Capability | Reported in |
|---|---|---|---|
| T0 | – | Unmodified executable | all tables |
| T1 | None | Functionality-preserving transformations | Table 8(a) |
| T2 | Surrogate detector | Transferred attacks | Table 8(a) |
| T3 | ProvEvi internals (white-box) | Anti-disassembly + loss-max | Table 8(a) |
| T3 (conflict-targeted) | ProvEvi internals | Loss-max + minimise κ(r) | Table 8(c), new in revised manuscript |

## Joint perturbation budget

A single byte-level edit can affect both the byte image and the CFG, so the
attack budget is **joint**, not per-view. See `attacks/threat_model.py` and
`configs/experiments/adversarial_tiers.yaml`.

## Attacks on the provenance map

Anti-disassembly tricks (opaque predicates, overlapping instructions, jumps
into the middle of instructions, bogus control flow) target the structural
recovery path itself. The alignment-integrity channel (§4.8) cross-checks
Ghidra against Radare2; strongly inconsistent regions are flagged and
down-weighted via the reliability score.

## Out of scope

- Live operational attacks on vendor products.
- Supply-chain or hardware-level attackers.
- Attacks that require arbitrary execution; the pipeline is static only.
