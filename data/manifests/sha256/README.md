# SHA-256 manifests

One file per dataset, one SHA-256 (64 hex chars) per line followed by two
spaces and the relative filename (standard `sha256sum` format).

Example (illustrative):

```
f1d2…c0  bodmas/00/abc0.bin
8a3e…9d  bodmas/00/abc1.bin
```

Regenerate with:

```bash
cd data/raw/bodmas
find . -type f -name '*.bin' -print0 | sort -z | xargs -0 sha256sum > \
    ../../manifests/sha256/bodmas.sha256
```

Run integrity verification before training:

```bash
python scripts/01_validate_data.py --config configs/default.yaml
```
