# Data card

| Dataset | Period | Classes | Use |
|---|---|---|---|
| BODMAS | 2019-08 to 2020-09 | malware/benign (581 families) | random + temporal splits |
| SOREL-20M | 2017-01 to 2019-04 | malware/benign (11 tags) | 300,000-file subsample for large-scale random split |
| BIG-2015 | archived corpus | 9 families (multi-class) | multi-class evaluation |
| MOTIF | reports 2016-2021 | 454 families | family hold-out |
| MalwareBazaar-2025 (illustrative) | 2025-01 to 2025-06 | 83 families (AVclass2) | contemporary operational split |

## What gets recorded per sample

See `provevi/representations/sample_schema.py`. Every sample manifest entry
carries `sample_id`, `sha256`, `dataset`, `label`, optional `family_id` and
`first_seen`, and the split membership plus protocol.

## Licensing and redistribution

- Raw binaries are never redistributed via this repository.
- SHA-256 manifests are shared; they do not themselves contain copyrighted
  bytes.
- MalwareBazaar's terms require an account; follow them before using that
  corpus. Family labels via AVclass2 are a derived product and inherit the
  underlying AV engines' terms.

## Safety notes

- Keep all raw datasets on an isolated host.
- `data/raw/` is Git-ignored.
- Do not open samples in Windows Explorer or let AV scanners quarantine them
  during a run.
