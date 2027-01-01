import json
from dataclasses import asdict, dataclass
from datetime import datetime, timezone

@dataclass(frozen=True)
class AuditEvent:
    layer: str
    component: str
    decision: str
    reason: str
    timestamp: str

def build_audit_event(layer: str, component: str, allowed: bool, reason: str) -> AuditEvent:
    return AuditEvent(
        layer=layer,
        component=component,
        decision="ALLOW" if allowed else "DENY",
        reason=reason,
        timestamp=datetime.now(timezone.utc).isoformat(),
    )

def to_audit_json(event: AuditEvent) -> str:
    return json.dumps(asdict(event), sort_keys=True)
