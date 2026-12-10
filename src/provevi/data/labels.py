"""Label normalisation and class mapping."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class LabelMap:
    """Maps between source labels and canonical integer ids."""

    classes: tuple[str, ...]

    def to_id(self, label: str) -> int:
        return self.classes.index(label)

    def to_name(self, cid: int) -> str:
        return self.classes[cid]


BINARY = LabelMap(classes=("benign", "malware"))
BIG2015 = LabelMap(classes=(
    "Ramnit", "Lollipop", "Kelihos_v3", "Vundo", "Simda",
    "Tracur", "Kelihos_v1", "Obfuscator.ACY", "Gatak",
))


def normalise_label(src_label: str, task: str) -> str:
    """Normalise a raw dataset label into the canonical name for ``task``."""
    if task == "binary":
        return "malware" if str(src_label).lower() not in {"benign", "clean", "0", "false"} else "benign"
    if task == "big2015":
        if src_label in BIG2015.classes:
            return src_label
        raise ValueError(f"unknown BIG-2015 label: {src_label!r}")
    return src_label
