"""One structured log line per rejected transaction request.

Only time, route, HTTP status and a reason category are recorded. Tokens,
secrets and raw request bodies must never be passed to this module.
"""
import logging
from datetime import datetime, timezone

logger = logging.getLogger("jeson.rejections")


def log_rejection(route: str, status_code: int, category: str) -> None:
    logger.warning(
        "rejected ts=%s route=%s status=%d category=%s",
        datetime.now(timezone.utc).isoformat(timespec="milliseconds"),
        route,
        status_code,
        category,
    )
