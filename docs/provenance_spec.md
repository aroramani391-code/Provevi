# Provenance specification

## Definitions

- **π: V → I.** Each recovered basic block maps to a half-open file-offset
  interval `[s_v, e_v) ⊆ [0, |b|)`.
- **R(b) = R_blk ∪ R_sec ∪ R_unc.** The file bytes are partitioned into
  basic-block, section and uncovered regions.
- **Bounded context c(r).** Section-table entry, optional-header fields,
  relocation and import-thunk entries, incident edges (type + relative
  target offset), raster phase φ(r) = s_r mod W, boundary-row bytes.

## Span-soundness (Definition 3)

A region is **span-sound** if its features are determined solely by the
bytes within the region and its bounded context:

```
h_v(r) = ψ_v(b[π(r)], c(r)),   v ∈ {B, G}
```

## Edit correspondence (Definition 4)

A monotone partial alignment map μ_T sends each byte position of the
original file to its position in the modified file; μ_T(i) = ⊥ means byte
i has no counterpart after the edit. Insertions and deletions follow the
generator edit log; external transformations fall back to diff-match-patch
20230430 byte mode with a minimum matching run of 64 bytes.

A region is **context-preserved** iff `T(r) ∈ R(T(b)) ∧ c(T(r)) = c(r)`,
**recovery-perturbed** iff `T(r)` cannot be recovered, and
**context-perturbed** iff `T(r)` is recovered but `c(T(r)) ≠ c(r)`.

## Assumptions for hierarchical aggregation (Section 4.6.1, revised paper)

Dempster's rule at the function level assumes:

- (A1) Distinct functions have disjoint byte spans in R_blk.
- (A2) Statistical and instruction-embedding features of different
  functions are computed on non-overlapping bytes.
- (A3) The alignment-integrity channel marks suspect regions and
  down-weights them before they enter the function-level opinion.

**Limitations.** These assumptions are empirical and can be violated when
functions share dead code, imported library stubs or common runtime glue
(see Section 6.11; residual inflation 0.041 ± 0.019 on shared-hash BODMAS
files). A strictly cautious composition at every level is available as an
ablation at the cost of lower file-level confidence (Table 6(d)).

## Integrity assertions

- Every block interval lies within `[0, |b|)`.
- Block intervals do not overlap each other.
- Edit logs are monotone in `src_range.start`.
- `R_blk ∪ R_unc` covers `[0, |b|)` after the containment relation is
  applied.
