"""Server-side mode, chosen once from the environment when the server starts.

``functional`` (default) persists B transactions and enforces jti reuse.
``benchmark`` skips all database access on both paths so that k6 measures only
the processing cost of a JSON body (A) versus verifying a JWT (B). Clients have
no way to switch the mode.
"""
import os

FUNCTIONAL = "functional"
BENCHMARK = "benchmark"
_MODES = {FUNCTIONAL, BENCHMARK}


def transaction_mode() -> str:
    mode = os.getenv("TRANSACTION_MODE", FUNCTIONAL).strip().lower() or FUNCTIONAL
    if mode not in _MODES:
        raise RuntimeError(
            f"TRANSACTION_MODE must be one of {sorted(_MODES)}, got {mode!r}."
        )
    return mode


def is_benchmark_mode() -> bool:
    return transaction_mode() == BENCHMARK
