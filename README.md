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
