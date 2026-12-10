"""Two-stage trainer: 5 epochs with frozen encoders, then unfrozen at 1e-5."""

from __future__ import annotations

from dataclasses import dataclass

from provevi.training.callbacks import EarlyStopping, MetricLogger


@dataclass
class TrainerConfig:
    max_epochs: int = 30
    batch_size: int = 128
    learning_rate: float = 1.0e-4
    weight_decay: float = 5.0e-4
    patience: int = 10
    encoder_freeze_epochs: int = 5
    encoder_unfreeze_lr: float = 1.0e-5
    mixed_precision: str = "bf16"


class Trainer:
    def __init__(self, model, optimizer, train_loader, val_loader, cfg: TrainerConfig):
        self.model = model
        self.optimizer = optimizer
        self.train_loader = train_loader
        self.val_loader = val_loader
        self.cfg = cfg
        self.log = MetricLogger()
        self.es = EarlyStopping(patience=cfg.patience, mode="max")

    def _freeze(self, freeze: bool) -> None:
        for mod_name in ("byte_enc", "graph_enc"):
            mod = getattr(self.model, mod_name, None)
            if mod is None:
                continue
            for p in mod.parameters():
                p.requires_grad = not freeze

    def fit(self, loss_fn) -> MetricLogger:   # pragma: no cover
        import torch

        device = next(self.model.parameters()).device
        for epoch in range(self.cfg.max_epochs):
            if epoch == 0:
                self._freeze(True)
            if epoch == self.cfg.encoder_freeze_epochs:
                self._freeze(False)
                for g in self.optimizer.param_groups:
                    g["lr"] = self.cfg.encoder_unfreeze_lr

            self.model.train()
            for batch in self.train_loader:
                self.optimizer.zero_grad()
                with torch.autocast(device_type=device.type, dtype=torch.bfloat16):
                    loss = loss_fn(self.model, batch)
                loss.backward()
                self.optimizer.step()

            val_acc = self._evaluate()
            self.log.log(epoch, val_acc=val_acc)
            if self.es.step(val_acc):
                break
        return self.log

    def _evaluate(self) -> float:   # pragma: no cover
        return 0.0
