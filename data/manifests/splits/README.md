# Split manifests

Each split manifest is JSONL, one record per sample. Records carry at least:

```
{"sample_id": "bodmas-00abcd", "sha256": "f1d2...c0",
 "dataset": "bodmas", "label": "malware", "family_id": "emotet",
 "first_seen": "2020-02-14", "split": "train", "split_protocol": "temporal"}
```

Generate with `python scripts/03_build_splits.py --config configs/data/<dataset>.yaml`.

Illustrative stub files are included so that the pipeline wiring can be
tested. Replace them with the real manifests before publishing any result.
