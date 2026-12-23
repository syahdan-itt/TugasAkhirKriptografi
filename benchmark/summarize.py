"""Ringkas hasil mentah k6 menjadi median antar-percobaan dan overhead JWT.

Pemakaian:  python benchmark/summarize.py benchmark/results/raw.jsonl

Setiap baris berkas masukan adalah satu percobaan (JSON) dengan kunci:
target (A/B), vus, rps, avg_ms, p95_ms, p99_ms, error_pct, check_fail_pct.
Percobaan dengan error_pct > 1 atau check_fail_pct > 0 ditandai tidak valid dan
dikeluarkan dari median. Persentil p95/p99 di tiap percobaan dihitung k6 dari
sampel percobaan itu; yang dilaporkan di sini adalah median antar-percobaan.

Overhead (%) = (B - A) / A * 100 untuk metrik dan beban yang sama (A > 0).
"""
import json
import statistics
import sys
from collections import defaultdict

METRICS = [
    ("rps", "RPS (req/s)"),
    ("avg_ms", "Rata-rata (ms)"),
    ("p95_ms", "p95 (ms)"),
    ("p99_ms", "p99 (ms)"),
    ("error_pct", "Error (%)"),
]
MAX_ERROR_PCT = 1.0


def is_valid(run: dict) -> bool:
    return run["error_pct"] <= MAX_ERROR_PCT and run["check_fail_pct"] == 0


def overhead_pct(a: float, b: float) -> float | None:
    """(B - A) / A * 100, hanya bila A > 0."""
    if a is None or b is None or a <= 0:
        return None
    return (b - a) / a * 100


def load(path: str) -> list[dict]:
    with open(path, encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def summarize(runs: list[dict]) -> dict[int, dict[str, dict]]:
    grouped: dict[tuple[int, str], list[dict]] = defaultdict(list)
    for run in runs:
        grouped[(run["vus"], run["target"])].append(run)

    result: dict[int, dict[str, dict]] = defaultdict(dict)
    for (vus, target), items in sorted(grouped.items()):
        valid = [r for r in items if is_valid(r)]
        entry = {"runs": len(items), "valid": len(valid), "samples": sum(r["requests"] for r in valid)}
        for key, _ in METRICS:
            entry[key] = statistics.median(r[key] for r in valid) if valid else None
        result[vus][target] = entry
    return result


def fmt(value: float | None, digits: int = 2) -> str:
    return "n/a" if value is None else f"{value:.{digits}f}"


def render(summary: dict[int, dict[str, dict]]) -> str:
    lines = [
        "| Beban (VU) | Metrik | A (median) | B (median) | Overhead B vs A (%) |",
        "|---:|---|---:|---:|---:|",
    ]
    for vus in sorted(summary):
        a, b = summary[vus].get("A"), summary[vus].get("B")
        for key, label in METRICS:
            av = a[key] if a else None
            bv = b[key] if b else None
            over = overhead_pct(av, bv)
            lines.append(f"| {vus} | {label} | {fmt(av)} | {fmt(bv)} | {fmt(over, 1)} |")
    lines += ["", "| Beban (VU) | Jalur | Percobaan | Valid | Total sampel valid |", "|---:|---|---:|---:|---:|"]
    for vus in sorted(summary):
        for target, entry in sorted(summary[vus].items()):
            flag = "" if entry["valid"] == entry["runs"] else " (ada percobaan tidak valid)"
            lines.append(f"| {vus} | {target} | {entry['runs']} | {entry['valid']}{flag} | {entry['samples']} |")
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    print(render(summarize(load(argv[1]))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
