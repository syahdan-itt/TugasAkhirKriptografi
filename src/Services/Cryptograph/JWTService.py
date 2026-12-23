import base64
import hashlib
import hmac
import json
import os
import time

from dotenv import load_dotenv

load_dotenv()

default_header = {"typ": "JWT", "alg": "HS256"}


def b64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def b64url_decode(data: str) -> bytes:
    return base64.urlsafe_b64decode(data + "=" * (-len(data) % 4))


def _json_b64(obj: dict) -> str:
    return b64url_encode(json.dumps(obj, separators=(",", ":")).encode())


def _sign(signing_input: str) -> bytes:
    secret = os.getenv("JWT_SECRET")
    if not secret:
        raise RuntimeError("JWT_SECRET belum diset di .env")
    return hmac.new(secret.encode(), signing_input.encode(), hashlib.sha256).digest()


def generate_token(header: dict, payload: dict) -> str:
    signing_input = f"{_json_b64(header)}.{_json_b64(payload)}"
    return f"{signing_input}.{b64url_encode(_sign(signing_input))}"


def verify_token(token: str) -> dict:
    try:
        header_b64, payload_b64, signature_b64 = token.split(".")
    except ValueError:
        raise ValueError("Token harus punya 3 bagian dipisah titik.")

    expected = b64url_encode(_sign(f"{header_b64}.{payload_b64}"))
    if not is_valid_token(expected, signature_b64):
        raise ValueError("Signature tidak valid.")

    payload = json.loads(b64url_decode(payload_b64))
    if "exp" in payload and payload["exp"] < time.time():
        raise ValueError("Token expired.")
    return payload

def is_valid_token(header_dot_payload: str, signature_b64: str) -> bool:
    if not hmac.compare_digest(header_dot_payload, signature_b64):
        return False
    return True