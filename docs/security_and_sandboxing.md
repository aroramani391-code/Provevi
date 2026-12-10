# Security and sandboxing

## Non-negotiable

- **Static only.** The pipeline never executes a sample on the host.
- **No network while running.** Disable WiFi / Ethernet when running on an
  analyst workstation.
- **No AV during runs.** AV engines may quarantine samples mid-pipeline,
  corrupting results. Exclude `data/raw/` from AV while the pipeline runs,
  but keep AV active on the rest of the host.
- **Mount `data/raw/` noexec.** `mount -o remount,noexec /path/to/raw`.

## Sandbox for admissibility checks

Admissibility of a transformation (functionality-preservation) is validated
in a separate CAPE 2.4 sandbox. The ProvEvi pipeline sends the sample over
a dedicated socket and receives a verdict. It never launches the sample in
the primary process.

See `provevi.binary.sandbox_policy.SandboxPolicy` for the enforcement
hook.

## Credential hygiene

- No secrets in `configs/`, logs, run cards, or reports. A pre-commit hook
  rejects obvious key material.
- Use repository-local `configs/local/*.yaml` (ignored by Git) for any
  environment-specific override.

## Reporting a vulnerability

See `SECURITY.md` in the repository root.
