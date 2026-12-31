from dataclasses import dataclass
from typing import Tuple

@dataclass(frozen=True)
class ComputeNode:
    node_id: str
    region: str
    enclave_attested: bool
    latency_ms: float
    available_vcpu: int

def evaluate_node(node: ComputeNode, max_latency_ms: float = 50.0, min_vcpu: int = 2) -> Tuple[bool, str]:
    if not node.node_id.strip():
        return False, "DENY: missing node_id"
    if not node.enclave_attested:
        return False, "DENY: enclave attestation failed"
    if node.latency_ms > max_latency_ms:
        return False, "DENY: latency SLA exceeded"
    if node.available_vcpu < min_vcpu:
        return False, "DENY: insufficient vCPU"
    return True, "ALLOW: verified compute node"
