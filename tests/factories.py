"""Synthetic, repeatable transaction data for the A (plain JSON) and B (JWT) paths."""
import base64
import itertools
import json
import os
from datetime import datetime, timezone

import jwt

LIFETIME_SECONDS = 60
_counter = itertools.count(1)


def next_jti(prefix: str = "test") -> str:
    """Return a fresh jti (<= 36 characters) for each independent transaction."""
    return f"{prefix}-{next(_counter):06d}"


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def make_payload(
    *,
    now: datetime | None = None,
    sub: str = "rekening-001",
    amount: int = 10_000,
    jti: str | None = None,
    lifetime: int = LIFETIME_SECONDS,
) -> dict[str, object]:
    """Five-attribute payload; A sends it as-is, B signs exactly the same dict."""
    issued_at = int((now or utc_now()).timestamp())
    return {
        "sub": sub,
        "jti": jti or next_jti(),
        "iat": issued_at,
        "exp": issued_at + lifetime,
        "amount": amount,
    }


def sign(payload: dict[str, object], secret: str | None = None) -> str:
    return jwt.encode(payload, secret or os.environ["JWT_SECRET"], algorithm="HS256")


def make_pair(**kwargs: object) -> tuple[dict[str, object], dict[str, str]]:
    """Logically equivalent A and B request bodies for the same transaction."""
    payload = make_payload(**kwargs)
    return payload, {"transaction": sign(payload)}


def _b64(data: dict[str, object] | bytes) -> str:
    raw = data if isinstance(data, bytes) else json.dumps(data, separators=(",", ":")).encode()
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()


def tamper_payload(token: str, **changes: object) -> str:
    """Replace claims while keeping the original header and signature (U5)."""
    header, body, signature = token.split(".")
    padded = body + "=" * (-len(body) % 4)
    claims = json.loads(base64.urlsafe_b64decode(padded))
    claims.update(changes)
    return f"{header}.{_b64(claims)}.{signature}"


def corrupt_signature(token: str) -> str:
    """Flip the final signature characters so the MAC no longer matches (U4)."""
    head, signature = token.rsplit(".", 1)
    replacement = "A" if signature[-2] != "A" else "B"
    return f"{head}.{signature[:-2]}{replacement}{signature[-1]}"


def alg_none_token(payload: dict[str, object]) -> str:
    """Unsigned token with alg=none (U6)."""
    return f"{_b64({'alg': 'none', 'typ': 'JWT'})}.{_b64(payload)}."
