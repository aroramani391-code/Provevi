# ProvEvi

**Provenance-Aware Evidential Fusion for Calibrated and Localizable Multi-Modal Malware Detection and Classification**

> 
## 1. Research overview

ProvEvi combines two static views of a Portable Executable (PE) binary — a grayscale **byte image** and an **attributed control flow graph (ACFG)** — and aligns them through a **file-offset provenance map**. The aligned regions drive three downstream stages that distinguish ProvEvi from prior multi-modal detectors:

1. **Provenance-aligned contrastive learning.** Byte patches and CFG regions derived from the same byte-offset span are treated as positive pairs; in-file and cross-file regions are negatives.
2. **Agreement-based reliability and dependence-aware evidential fusion.** Cosine agreement between the two region embeddings drives a calibrated logistic reliability score ρ(r). Subjective-logic opinions are combined within each region with the **cautious conjunctive rule** (idempotent, so repeated identical evidence cannot inflate belief). Opinions are then aggregated block → function → file; the across-function step uses Dempster's rule under the assumptions documented in `docs/provenance_spec.md`.
3. **Localization and conformal abstention.** Regional conflict κ(r) is the localization score; file-level vacuity u_file drives a conformal abstention decision calibrated on a held-out set.

See the paper (reference list in `CITATION.cff`) for equations, theorems (P1 / P1-op / P1′ / P2 / P3 / P4) and full ablation study.

## 2. Safety and dataset access

- **Never execute PE samples on your host.** The pipeline is static-only; any execution-based admissibility check uses an external sandbox (CAPE 2.4, see `docs/security_and_sandboxing.md`).
- **Do not commit malware binaries or restricted datasets to Git.** `.gitignore` excludes `data/raw/`. Manifests under `data/manifests/` carry SHA-256 hashes and labels only.
-
## 3. Quick start

```bash
git clone https://github.com/<org>/provevi.git
cd provevi
python -m pip install -r requirements/base.txt
python -m pip install -r requirements/train-cu121.txt
python -m provevi.cli doctor            # verifies Python/CUDA/PyG/Ghidra/radare2
python scripts/01_validate_data.py --config configs/default.yaml
python scripts/02_build_manifests.py --config configs/default.yaml
python scripts/03_build_splits.py      --config configs/data/bodmas_temporal.yaml
python scripts/04_recover_binaries.py  --config configs/default.yaml --workers 4
python scripts/05_build_provenance.py  --config configs/default.yaml
python scripts/06_build_representations.py --config configs/default.yaml
python scripts/07_generate_transforms.py   --config configs/transforms/train_pool.yaml
python scripts/07_generate_transforms.py   --config configs/transforms/test_pool.yaml
python scripts/08_train.py             --config configs/experiments/temporal_split.yaml --seed 13
python scripts/09_fit_calibration.py   --config configs/experiments/temporal_split.yaml
python scripts/10_evaluate.py          --config configs/experiments/temporal_split.yaml
python scripts/11_run_ablations.py     --config configs/experiments/ablations.yaml
python scripts/12_run_attacks.py       --config configs/experiments/adversarial_tiers.yaml
python scripts/13_export_paper_results.py --format all
```

## 4. Repository map

| Path | Purpose |
|---|---|
| `src/provevi/` | Python package (`provevi.*`), pipeline implementation. |
| `configs/` | YAML configs that drive the pipeline. No experiment values are hard-coded in code. |
| `data/` | Local data root. Raw files never committed; `manifests/` holds hashes/splits. |
| `scripts/` | Thin CLI wrappers (`00_check_environment.py` … `13_export_paper_results.py`). |
| `experiments/` | Per-protocol run manifests; one directory per dataset × protocol × seed × config. |
| `artifacts/` | Checkpoints, embeddings, calibration thresholds, predictions, provenance audits. |
| `reports/` | Auto-generated paper-style figures, tables, metrics and run cards. |
| `tests/` | Unit / integration / regression tests; synthetic fixtures only. |
| `docs/` | Architecture, data card, model card, threat model, reproduction guide, safety. |
| `.github/` | CI workflows, issue and PR templates. |

## 5. Supported datasets (configuration-driven)

| Dataset | Config | Notes |
|---|---|---|
| BODMAS (random) | `configs/data/bodmas_random.yaml` | 70/15/15 stratified split. |
| BODMAS (temporal) | `configs/data/bodmas_temporal.yaml` | Cut: 1 March 2020; 7 monthly windows. |
| SOREL-20M | `configs/data/sorel_300k.yaml` | 300,000-file stratified subsample. |
| BIG-2015 | `configs/data/big2015.yaml` | 9-class Kaggle challenge. |
| MOTIF (family hold-out) | `configs/data/motif_family_holdout.yaml` | 136 of 454 families held out. |


## 6. Reproduction commands by paper result

| Paper table / figure | Command |
|---|---|
| Table 3 (random split detection) | `python scripts/10_evaluate.py --config configs/experiments/random_split.yaml` |
| Table 4 (temporal + family hold-out) | `python scripts/10_evaluate.py --config configs/experiments/temporal_split.yaml` |
| Table 5 (calibration, conformal coverage) | `python scripts/09_fit_calibration.py && python scripts/10_evaluate.py --calibration` |
| Table 6 (property validation P1/P2/P4 + hierarchical fusion) | `python scripts/10_evaluate.py --properties` |
| Table 7 / 7(b) / 7(c) (localization + per-region-class breakdown) | `python scripts/10_evaluate.py --localization` |
| Table 8 (adversarial robustness T1–T3 + conflict-targeted) | `python scripts/12_run_attacks.py --config configs/experiments/adversarial_tiers.yaml` |
| Table 9 / 9(a) (ablations + inference efficiency) | `python scripts/11_run_ablations.py && python scripts/10_evaluate.py --efficiency` |
| Figures 1–9 | `python scripts/13_export_paper_results.py --figures` |

## 7. Licence and citation

- Source code is released under the licence in `LICENSE` (subject to confirmation of ownership for every third-party component — see `docs/architecture.md`).
- Please cite the paper as described in `CITATION.cff`.

## 8. Contributing, security, conduct

- Bug reports and reproduction issues: `.github/ISSUE_TEMPLATE/`.
- Vulnerability disclosure: `SECURITY.md`.
- Contribution rules: `CONTRIBUTING.md`.
- Code of conduct: `CODE_OF_CONDUCT.md`.

## 9. Limitations (reproduced from the paper)

- Transformations that destroy a region's context still degrade localization (Section 6.5.2, Table 7(c) recovery-perturbed column).
- Conformal coverage guarantees apply only on exchangeable (random-split) data; temporal and family-holdout coverage figures are empirical observations.
- Adaptive white-box attacks that minimise κ(r) directly raise ASR to 48.37 % (Table 8(c)), so ProvEvi is weakest in exactly that setting.
- Hierarchical Dempster fusion at the function level under-weights correlated evidence on files that share basic-block hashes (Section 6.11).
