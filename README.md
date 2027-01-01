# OSDE Platform (`amareermias3-ux/osde-platform`)

Open-source 5-layer Sovereign Digital Ecosystem (OSDE) reference architecture and zero-trust guardrails.

## 5-Layer Architecture
| Layer | Directory | Core Module | Focus |
| --- | --- | --- | --- |
| 1 | `01-identity` | `identity_gate.py` | Zero-Trust identity, SPIFFE & mTLS validation |
| 2 | `02-ai-control-plane` | `agent_gate.py` & OPA/Rego | AI agent control gate & policy checks |
| 3 | `03-settlement-ledger` | `ledger.py` | Double-entry hash-chained ledger |
| 4 | `04-infra-compute` | `compute_guard.py` | Enclave attestation & latency/vCPU SLA |
| 5 | `05-edge-ot-bridge` | `ot_guard.py` | OT/ICS zone check, signing & interlock |

## Quickstart
```powershell
python -m unittest discover -s tests -v
```

Current release: `v0.4.0` (Apache-2.0).

## Release Summary (`v0.7.0` – `v1.0.0`)

- **`v0.7.0`** (`5074c6b`): Identity audit end-to-end verification (`tests/test_identity_audit_e2e.py`) aligned with `IdentityToken` (PR #9).
- **`v1.0.0`** (`41b1104`): Cross-layer audit JSON emission across OSDE layers (PR #11), followed by `agent_gate.py` high-risk cap test coverage (PR #12).

## Cross-Layer Audit E2E Coverage

| Layer | Module / Guardrail | Audit E2E Test | Status |
| :--- | :--- | :--- | :--- |
| `00-common` | `audit_log.py` | `tests/test_audit_log.py` | Verified |
| `01-identity` | `identity_gate.py` (`IdentityToken`) | `tests/test_identity_audit_e2e.py` | Verified |
| `02-ai-control-plane` | `agent_gate.py` + `agent_guardrail.rego` | `tests/test_control_plane_audit_e2e.py`, `tests/test_agent_gate.py` | Verified |
| `03-settlement-ledger` | `ledger.py` (`DoubleEntryLedger`) | `tests/test_ledger_audit_e2e.py` | Verified |
| `04-infra-compute` | `compute_guard.py` | `tests/test_compute_guard.py` | Verified |
| `05-edge-ot-bridge` | `ot_guard.py` | `tests/test_e2e_pipeline.py` | Verified |
