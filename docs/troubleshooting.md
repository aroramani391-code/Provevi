# Troubleshooting

### `provevi doctor` reports Ghidra MISSING

Install Ghidra 11.3.1 and export `GHIDRA_INSTALL_DIR`. The `analyzeHeadless`
binary must be on `$PATH` (or the adapter must resolve it through
`$GHIDRA_INSTALL_DIR/support/analyzeHeadless`).

### `01_validate_data.py` reports SHA-256 mismatches

- Did the dataset update its manifest? Re-pull the official manifest.
- Did the file transfer truncate? Check `wget`/`curl` exit codes and sizes.
- Are you pointing at the wrong `data/raw/<dataset>` root? Check the
  resolved config with `provevi show-config --config configs/default.yaml`.

### Conformal coverage on the temporal split is far below the nominal level

Expected: coverage is empirical under drift, not guaranteed. Enable monthly
rolling recalibration (Section 6.3.1) or ACI (Section 6.10). Values below
the paper's target may also indicate a calibration leakage; check that the
calibration set is drawn from the 30-day window before the cut and never
overlaps the test months.

### CUDA OOM at batch 128

Reduce `training.batch_size` in the active experiment config, or disable
graph-encoder gradient checkpointing only if you have at least 24 GB of GPU
memory. The pipeline was validated at ≤ 6.8 GB on an A100-40 GB.

### Model loads but outputs NaN

Check `configs/model/evidential_head.yaml`: `u_min = 0.30` is required for
uncovered regions. Also check that the reliability link parameters
(`γ₀ = −4.18`, `γ₁ = 7.63`) were loaded, not re-fitted on a tiny subset.

### Pre-commit hook complains about a large file

Add it to `.gitattributes` as LFS-tracked, or (better) keep it outside the
repo. The scaffold's `.gitignore` excludes the usual suspects (`data/raw/`,
`artifacts/checkpoints/`), so a leftover artefact was likely moved manually.
