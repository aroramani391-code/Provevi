# Reproduction guide

## 0. Prerequisites

- Linux host, 200 GiB free, isolated from the network **and** from the rest
  of your filesystem (`data/raw/` mounted noexec).
- Python 3.11, CUDA 12.1 driver.
- Ghidra 11.3.1 and Radare2 5.9.8 installed; exported as `GHIDRA_INSTALL_DIR`
  and `R2_BIN` respectively.
- `GB_ACCESS_ACCEPTED=1` or similar flag that signifies you have accepted
  every dataset's terms of use.

## 1. Install

```bash
python -m pip install -r requirements/base.txt
python -m pip install --extra-index-url https://download.pytorch.org/whl/cu121 \
    -r requirements/train-cu121.txt
python -m pip install -r requirements/analysis-tools.txt
python -m pip install -e .
python -m provevi.cli doctor
```

## 2. Acquire datasets

Follow `data/README.md`. Place binaries under `data/raw/<dataset>/`.

## 3. Verify and split

```bash
python scripts/01_validate_data.py --config configs/default.yaml
python scripts/02_build_manifests.py --config configs/default.yaml
for proto in bodmas_random bodmas_temporal sorel_300k big2015 motif_family_holdout malwarebazaar_2025; do
  python scripts/03_build_splits.py --config configs/data/${proto}.yaml
done
```

## 4. Recover binaries, build provenance, build representations

```bash
python scripts/04_recover_binaries.py  --config configs/default.yaml --workers 4
python scripts/05_build_provenance.py  --config configs/default.yaml
python scripts/06_build_representations.py --config configs/default.yaml
```

## 5. Generate transformations (disjoint pools)

```bash
python scripts/07_generate_transforms.py --config configs/transforms/train_pool.yaml
python scripts/07_generate_transforms.py --config configs/transforms/test_pool.yaml
```

## 6. Train five seeds

```bash
for SEED in 13 97 271 1033 2029; do
  python scripts/08_train.py --config configs/experiments/temporal_split.yaml --seed ${SEED}
done
```

## 7. Calibrate and evaluate

```bash
python scripts/09_fit_calibration.py  --config configs/experiments/temporal_split.yaml
python scripts/10_evaluate.py         --config configs/experiments/temporal_split.yaml --calibration --localization --properties
python scripts/11_run_ablations.py    --config configs/experiments/ablations.yaml
python scripts/12_run_attacks.py      --config configs/experiments/adversarial_tiers.yaml
python scripts/13_export_paper_results.py --format all --figures
```

## 8. Compare against the paper

Compare the generated tables under `reports/tables/` with the paper's
Tables 3–9. Record any difference in `reports/reproduction_log.md`.
