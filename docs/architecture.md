# Architecture

## Pipeline

```
          ┌───────────────┐       ┌───────────────┐      ┌─────────────────────┐
PE  ───►  │  PE parser    │ ────► │ Ghidra 11.3.1 │ ───► │ provenance map π    │
          └───────────────┘       │ (primary)     │      │ regions (block,     │
                                  └──────┬────────┘      │ function, section,  │
                                         │               │ uncovered)          │
                                  ┌──────▼────────┐      └──────────┬──────────┘
                                  │ Radare2 5.9.8 │                 │
                                  │ (secondary)   │                 │
                                  └──────┬────────┘                 │
                                         │                          │
                                  ┌──────▼──────────┐               │
                                  │ span-consistency│──── alignment-integrity channel
                                  │ residual        │
                                  └─────────────────┘
                                                                    │
          ┌───────────────┐      byte raster + region patches       │
          │ byte CNN f_B  │ ◄──────────────────────────────────────┤
          └───────┬───────┘                                         │
                  │                                                 │
          ┌───────▼───────┐       instruction embeddings + 11-D     │
          │ GIN f_G       │ ◄─────────────────────────────────────── (inside region)
          └───────┬───────┘
                  │
            z_B, z_G  ───► cosine agreement ──► reliability link ρ(r)
                  │
            evidential heads ─► subjective-logic opinion (b, u)
                  │
            within-region  : cautious conjunctive rule → b, u, κ(r)
            function-level : block → function aggregation (ρ-weighted)
            file-level     : Dempster across functions → file opinion
                  │
            file vacuity u_file ─► conformal abstention (τ̂)
            κ(r) over regions   ─► localization score
```

## Key design decisions

- **Primary vs secondary disassembler.** Ghidra feeds every downstream stage
  and provides the authoritative CFG. Radare2 is used only by the
  alignment-integrity channel; its output never silently replaces Ghidra's.
- **Provenance is identity.** Every region carries `(start_offset, end_offset)`
  in original file coordinates. Edits propagate through a monotone partial
  alignment map μ_T (Definition 4).
- **Cautious within, Dempster across.** Within-region, the two views share a
  byte substrate and the cautious rule guards against inflating correlated
  evidence. Across functions, distinct functions carry (empirically) weaker
  shared-origin dependence and Dempster's rule produces the file-level
  opinion. See `docs/provenance_spec.md` for the explicit assumptions.
- **Conformal abstention is a coverage guarantee, not a selective-accuracy
  guarantee.** The three quantities (coverage, selective accuracy, overall
  accuracy) are reported separately per `docs/model_card.md`.
