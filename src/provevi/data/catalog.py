"""Dataset registry.

This is the single source of truth for dataset identity. Add a new dataset
by registering a :class:`DatasetSpec` here and adding a YAML config under
``configs/data/``.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DatasetSpec:
    name: str
    description: str
    supports_random: bool = True
    supports_temporal: bool = False
    supports_family_holdout: bool = False
    supports_operational: bool = False
    license_note: str = ""


DATASET_CATALOG: dict[str, DatasetSpec] = {
    "bodmas": DatasetSpec(
        name="bodmas",
        description="Disarmed PE binaries with timestamps and family labels.",
        supports_random=True,
        supports_temporal=True,
        license_note="Academic use; requires signed terms of use.",
    ),
    "sorel20m": DatasetSpec(
        name="sorel20m",
        description="Large-scale disarmed PE corpus; 300,000-file subsample used here.",
        supports_random=True,
        license_note="Academic use; see Sophos/SOREL-20M terms.",
    ),
    "big2015": DatasetSpec(
        name="big2015",
        description="Microsoft Malware Classification Challenge (BIG-2015); 9 families.",
        supports_random=True,
        license_note="Kaggle competition rules.",
    ),
    "motif": DatasetSpec(
        name="motif",
        description="MOTIF family-labelled dataset; 454 families, 136 held out.",
        supports_family_holdout=True,
        license_note="Academic use; labels derived from threat-intelligence reports.",
    ),
    "malwarebazaar_2025": DatasetSpec(
        name="malwarebazaar_2025",
        description="MalwareBazaar Jan–Jun 2025 operational split (illustrative).",
        supports_operational=True,
        license_note="abuse.ch terms; account required.",
    ),
}
