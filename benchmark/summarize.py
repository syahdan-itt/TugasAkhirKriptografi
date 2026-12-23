"""Rangkum hasil k6 (kartu 019).

Masukan: berkas `k6 run --summary-export` bernama `<skenario>_<vus>_<ulangan>.json`
(mis. `B_50_2.json`) di satu folder. Keluaran: median antarpercobaan per
kombinasi skenario/VU dan overhead (B-A)/A serta (C-A)/A.

Pemakaian: python benchmark/summarize.py benchmark/results
"""
import json
import re
import statistics
import sys
from pathlib import Path

METRICS = ("rps", "avg", "p95", "p99", "error_pct")


def load_trial(path: Path) -> dict:
    m = json.loads(path.read_text(encoding="utf-8"))["metrics"]
    dur, reqs, failed = m["http_req_duration"], m["http_reqs"], m["http_req_failed"]
    pick = lambda d, k: d[k] if k in d else d["values"][k]
    return {
        "rps": pick(reqs, "rate"),
        "avg": pick(dur, "avg"),
        "p95": pick(dur, "p(95)"),
        "p99": pick(dur, "p(99)"),
        "error_pct": 100 * pick(failed, "value" if "value" in failed else "rate"),
    }


def medians(folder: Path) -> tuple[dict, dict]:
    groups: dict[tuple[str, int], list[dict]] = {}
    for path in sorted(folder.glob("*.json")):
        m = re.fullmatch(r"([ABC])_(\d+)_(\d+)", path.stem)
        if m:
            groups.setdefault((m[1], int(m[2])), []).append(load_trial(path))
    med = {
        k: {n: statistics.median(t[n] for t in trials) for n in METRICS}
        for k, trials in groups.items()
    }
    return med, {k: len(v) for k, v in groups.items()}


def overhead(med: dict, scenario: str, vus: int, metric: str) -> float | None:
    a, x = med.get(("A", vus)), med.get((scenario, vus))
    if not a or not x or a[metric] == 0:
        return None
    return (x[metric] - a[metric]) / a[metric] * 100


def main(folder: str) -> None:
    med, counts = medians(Path(folder))
    print("skenario,vus,ulangan,rps,avg_ms,p95_ms,p99_ms,error_pct")
    for (s, v), row in sorted(med.items()):
        print(f"{s},{v},{counts[(s, v)]},{row['rps']:.2f},{row['avg']:.3f},"
              f"{row['p95']:.3f},{row['p99']:.3f},{row['error_pct']:.3f}")
    print("\nvus,skenario,metrik,overhead_pct")
    for v in sorted({k[1] for k in med}):
        for s in "BC":
            for metric in ("avg", "p95", "p99"):
                o = overhead(med, s, v, metric)
                if o is not None:
                    print(f"{v},{s},{metric},{o:.2f}")


if __name__ == "__main__":
    main(sys.argv[1])
