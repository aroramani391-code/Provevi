# experiments/

One directory per `dataset × protocol × seed × config`.

Layout for each run:

```
experiments/<protocol>/<dataset>/seed-<N>/
├── run_card.json              # from provevi.reporting.run_card
├── config_snapshot.yaml       # exact resolved config the run used
├── metrics/                   # per-epoch and final JSON metrics
├── predictions/               # per-sample and per-region predictions (Parquet / JSONL)
└── logs/                      # structured JSON logs
```

Never overwrite a previous result silently. The numbered scripts assume the
run directory is empty or an explicit ``--overwrite`` flag was passed.
