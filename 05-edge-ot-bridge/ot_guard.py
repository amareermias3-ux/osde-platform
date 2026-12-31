from dataclasses import dataclass
from typing import Iterable, Tuple

@dataclass(frozen=True)
class OtCommand:
    device_id: str
    zone: str
    command: str
    safety_interlock_ok: bool
    signed: bool

def evaluate_ot_command(cmd: OtCommand, allowed_zones: Iterable[str]) -> Tuple[bool, str]:
    if not cmd.device_id.strip():
        return False, "DENY: missing device_id"
    if cmd.zone not in set(allowed_zones):
        return False, "DENY: unauthorized OT zone"
    if not cmd.signed:
        return False, "DENY: unsigned OT command"
    if not cmd.safety_interlock_ok:
        return False, "DENY: safety interlock failed"
    return True, "ALLOW: verified OT command"
