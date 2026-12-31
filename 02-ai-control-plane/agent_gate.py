from dataclasses import dataclass
from typing import Set

ALLOWED_READ_ACTIONS: Set[str] = {"read_telemetry", "run_unit_tests", "draft_report"}
HIGH_RISK_ACTIONS: Set[str] = {"settle_transfer", "deploy_prod", "ot_command"}

@dataclass(frozen=True)
class ActionRequest:
    actor_id: str
    mtls_verified: bool
    action_type: str
    target_env: str
    amount: float = 0.0
    max_cap: float = 1000.0
    human_signed: bool = False

def evaluate_action(req: ActionRequest) -> tuple[bool, str]:
    if not req.mtls_verified:
        return False, "DENY: mTLS identity not verified"
    if req.action_type in ALLOWED_READ_ACTIONS and req.target_env in {"dev", "staging"}:
        return True, "ALLOW: low-risk sandbox action"
    if req.action_type in HIGH_RISK_ACTIONS:
        if not req.human_signed:
            return False, "DENY: human-in-the-loop signature required"
        if req.amount > req.max_cap:
            return False, "DENY: exceeds policy cap"
        return True, "ALLOW: signed high-risk action"
    return False, "DENY: action outside policy"
