import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "benchmark"))
import summarize  # noqa: E402


def write(folder, name, avg, p95=0, rps=100):
    data = {"metrics": {
        "http_req_duration": {"avg": avg, "p(95)": p95 or avg, "p(99)": avg * 2},
        "http_reqs": {"count": 1, "rate": rps},
        "http_req_failed": {"value": 0.0},
    }}
    (folder / f"{name}.json").write_text(json.dumps(data))


def test_median_and_overhead(tmp_path):
    for i, v in enumerate((9, 10, 11), 1):
        write(tmp_path, f"A_10_{i}", v)
    for i, v in enumerate((12, 13, 100), 1):  # pencilan tidak memengaruhi median
        write(tmp_path, f"B_10_{i}", v)
    med, counts = summarize.medians(tmp_path)
    assert med[("A", 10)]["avg"] == 10 and counts[("B", 10)] == 3
    assert med[("B", 10)]["avg"] == 13
    assert summarize.overhead(med, "B", 10, "avg") == 30.0
    assert summarize.overhead(med, "C", 10, "avg") is None
