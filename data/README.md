# Data root

> **This directory is deliberately empty in the committed repository.**
> No raw malware samples, no restricted datasets, no third-party binaries.
> Everything under `data/raw/` is excluded from Git by `.gitignore`.

## Layout

```
data/
├── raw/                        # user-populated; never committed
│   ├── bodmas/
│   ├── sorel20m/
│   ├── big2015/
│   ├── motif/
│   └── malwarebazaar_2025/
├── interim/                    # parser/recovery intermediates
├── processed/
│   ├── byte_images/
│   ├── cfg/
│   ├── provenance/
│   ├── regions/
│   └── transformations/
├── manifests/
│   ├── sha256/                 # per-dataset SHA-256 lists
│   ├── splits/                 # train/validation/calibration/test membership
│   └── family_holdout/         # MOTIF family hold-out lists
└── external/                   # permitted third-party metadata only
```

## Acquisition

| Dataset | Access | Terms |
|---|---|---|
| **BODMAS** | https://whyisyoung.github.io/BODMAS/ | Academic, with signed terms of use. |
| **SOREL-20M** | https://github.com/sophos-ai/SOREL-20M | Academic, with S3 pull of pre-disarmed PEs. |
| **BIG-2015** | https://www.kaggle.com/c/malware-classification | Kaggle Competition rules; .bytes and .asm already provided. |
| **MOTIF** | https://github.com/boozallen/MOTIF | Academic; family labels from threat-intelligence reports. |
| **MalwareBazaar-2025** | https://bazaar.abuse.ch | Terms require account and acknowledgement. |

For every dataset:

1. Download into `data/raw/<dataset>/` on an **isolated analysis host**.
2. Run `python scripts/01_validate_data.py --config configs/default.yaml` to
   check SHA-256s against the dataset's own manifest.
3. Run `python scripts/02_build_manifests.py --config configs/default.yaml`
   to produce `data/manifests/sha256/<dataset>.sha256` and the split-input
   label JSONL.

## Safety

- Mount `data/raw/` with `noexec`.
- Keep the host air-gapped during pipeline runs.
- Never share the contents of `data/raw/` with third parties; share
  SHA-256 manifests only.
- Do not run the sandbox admissibility check (CAPE) on a production host.

## Benign corpus

41,286 files from Windows system directories (Windows 10 21H2, Windows 11
22H2, Server 2019) and 35,856 from package managers (Chocolatey, winget)
form the benign reference, per Appendix B of the paper. These are not
redistributed; a collection script is in `scripts/02_build_manifests.py`.
