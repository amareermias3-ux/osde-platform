from dataclasses import dataclass
from typing import Iterable, Tuple

@dataclass(frozen=True)
class IdentityToken:
    subject: str
    issuer: str
    spiffe_id: str
    mtls_cert_valid: bool
    expires_at_epoch: int

def validate_identity(token: IdentityToken, now_epoch: int, allowed_issuers: Iterable[str], expected_trust_domain: str) -> Tuple[bool, str]:
    if not token.subject.strip():
        return False, "DENY: missing subject"
    if token.issuer not in set(allowed_issuers):
        return False, "DENY: untrusted issuer"
    if not token.spiffe_id.startswith(f"spiffe://{expected_trust_domain}/"):
        return False, "DENY: invalid SPIFFE trust domain"
    if not token.mtls_cert_valid:
        return False, "DENY: mTLS certificate invalid or expired"
    if token.expires_at_epoch <= now_epoch:
        return False, "DENY: token expired"
    return True, "ALLOW: verified zero-trust identity"
