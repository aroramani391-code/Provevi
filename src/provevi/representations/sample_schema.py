"""Canonical sample data contract (JSON schema)."""

from __future__ import annotations

from jsonschema import validate

SAMPLE_SCHEMA = {
    "type": "object",
    "required": ["sample_id", "sha256", "dataset", "label", "split", "split_protocol"],
    "properties": {
        "sample_id":      {"type": "string"},
        "sha256":         {"type": "string", "pattern": "^[0-9a-f]{64}$"},
        "dataset":        {"type": "string"},
        "label":          {"type": ["string", "integer"]},
        "first_seen":     {"type": ["string", "null"]},
        "family_id":      {"type": ["string", "null"]},
        "file_size":      {"type": "integer", "minimum": 0},
        "split":          {"type": "string"},
        "split_protocol": {"type": "string"},
    },
    "additionalProperties": True,
}


REGION_SCHEMA = {
    "type": "object",
    "required": ["region_id", "sample_id", "region_type", "start_offset", "end_offset"],
    "properties": {
        "region_id":    {"type": "string"},
        "sample_id":    {"type": "string"},
        "region_type":  {"type": "string", "enum": ["basic_block", "function", "section", "uncovered"]},
        "start_offset": {"type": "integer", "minimum": 0},
        "end_offset":   {"type": "integer", "minimum": 0},
        "section_id":   {"type": ["string", "null"]},
        "function_id":  {"type": ["string", "null"]},
        "block_id":     {"type": ["string", "null"]},
        "context_signature": {"type": "string"},
    },
    "additionalProperties": True,
}


def check_sample(record: dict) -> None:
    validate(instance=record, schema=SAMPLE_SCHEMA)


def check_region(record: dict) -> None:
    validate(instance=record, schema=REGION_SCHEMA)
