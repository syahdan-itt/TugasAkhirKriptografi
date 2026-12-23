import pytest

from benchmark.summarize import is_valid, overhead_pct, render, summarize


def run(target, vus, rps, avg, p95=10.0, p99=20.0, err=0.0, chk=0.0, n=1000):
    return {
        "target": target, "vus": vus, "rps": rps, "avg_ms": avg, "p95_ms": p95,
        "p99_ms": p99, "error_pct": err, "check_fail_pct": chk, "requests": n,
    }


def test_overhead_formula_matches_hand_calculation() -> None:
    assert overhead_pct(5.0, 8.0) == pytest.approx(60.0)  # (8-5)/5*100
    assert overhead_pct(100.0, 80.0) == pytest.approx(-20.0)


def test_overhead_is_undefined_when_a_is_not_positive() -> None:
    assert overhead_pct(0.0, 3.0) is None
    assert overhead_pct(None, 3.0) is None


def test_median_is_taken_across_runs_not_averaged() -> None:
    runs = [run("A", 10, r, a) for r, a in [(900, 5.0), (1000, 6.0), (2000, 50.0)]]

    entry = summarize(runs)[10]["A"]

    assert entry["rps"] == 1000 and entry["avg_ms"] == 6.0


def test_failed_runs_are_marked_and_excluded_from_the_median() -> None:
    runs = [run("B", 50, 500, 9.0), run("B", 50, 520, 9.5), run("B", 50, 9999, 1.0, err=5.0), run("B", 50, 1, 1.0, chk=2.0)]

    assert [is_valid(r) for r in runs] == [True, True, False, False]
    entry = summarize(runs)[50]["B"]

    assert (entry["runs"], entry["valid"]) == (4, 2)
    assert entry["rps"] == pytest.approx(510)


def test_table_reports_overhead_per_load_level() -> None:
    runs = [run("A", 10, 1000, 5.0), run("B", 10, 600, 8.0)]

    table = render(summarize(runs))

    assert "| 10 | Rata-rata (ms) | 5.00 | 8.00 | 60.0 |" in table
    assert "| 10 | RPS (req/s) | 1000.00 | 600.00 | -40.0 |" in table
